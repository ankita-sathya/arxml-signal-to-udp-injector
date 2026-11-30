from src.main import parse_arxml, build_udp_frame, inject_udp_frame, demo

def test_parse_arxml():
    signals = [
        {'name': 'EngineSpeed', 'value': 2000},
        {'name': 'ThrottlePosition', 'value': 50}
    ]
    expected = {'EngineSpeed': 2000, 'ThrottlePosition': 50}
    assert parse_arxml(signals) == expected

def test_build_udp_frame():
    signal_name = 'EngineSpeed'
    signal_value = 2000
    source_ecu = 'ECU1'
    target_ecu = 'ECU2'
    expected = {
        'source': 'ECU1',
        'target': 'ECU2',
        'signal': 'EngineSpeed',
        'value': 2000
    }
    assert build_udp_frame(signal_name, signal_value, source_ecu, target_ecu) == expected

def test_inject_udp_frame():
    udp_frame = {
        'source': 'ECU1',
        'target': 'ECU2',
        'signal': 'EngineSpeed',
        'value': 2000
    }
    expected = udp_frame
    assert inject_udp_frame(udp_frame) == expected

def test_demo():
    expected = {
        "EngineSpeed": {"signal": "EngineSpeed", "source": "ECU1", "target": "ECU2", "value": 2000},
        "ThrottlePosition": {"signal": "ThrottlePosition", "source": "ECU1", "target": "ECU2", "value": 50}
    }
    assert demo() == expected
