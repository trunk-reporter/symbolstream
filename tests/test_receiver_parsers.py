import json
import socket
import struct

import pytest

from symbolstream_recv import read_binary_message, read_json_message


def socket_pair_with(data: bytes):
    left, right = socket.socketpair()
    right.sendall(data)
    right.close()
    return left


def test_read_json_message():
    payload = json.dumps({"v": 2, "event": "call_start", "talkgroup": 123}).encode()
    conn = socket_pair_with(struct.pack("<I", len(payload)) + payload)
    try:
        assert read_json_message(conn)["talkgroup"] == 123
    finally:
        conn.close()


def test_read_binary_message():
    payload = struct.pack("<I", 123)
    conn = socket_pair_with(b"SY" + bytes([2, 2]) + struct.pack("<I", len(payload)) + payload)
    try:
        msg_type, body = read_binary_message(conn)
        assert msg_type == 2
        assert body == payload
    finally:
        conn.close()


def test_truncated_binary_payload_raises():
    conn = socket_pair_with(b"SY" + bytes([2, 2]) + struct.pack("<I", 8) + b"123")
    try:
        with pytest.raises(EOFError):
            read_binary_message(conn)
    finally:
        conn.close()
