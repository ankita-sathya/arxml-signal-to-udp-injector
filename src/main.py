import json

def parse_arxml(signals):
    """Parse ARXML to extract signal definitions."""
    return {signal['name']: signal['value'] for signal in signals}

def build_udp_frame(signal_name, signal_value, source_ecu, target_ecu):
    """Build a tagged VLAN 73 UDP notifier frame."""
    return {
        'source': source_ecu,
        'target': target_ecu,
        'signal': signal_name,
        'value': signal_value
    }

def inject_udp_frame(udp_frame):
    """Inject the UDP frame (simulated here)."""
    return udp_frame

def demo() -> dict:
    """Run the demo with small built-in realistic sample data."""
    signals = [
        {'name': 'EngineSpeed', 'value': 2000},
        {'name': 'ThrottlePosition', 'value': 50}
    ]
    source_ecu = 'ECU1'
    target_ecu = 'ECU2'
    
    parsed_signals = parse_arxml(signals)
    udp_frames = {name: build_udp_frame(name, value, source_ecu, target_ecu) for name, value in parsed_signals.items()}
    injected_frames = {name: inject_udp_frame(frame) for name, frame in udp_frames.items()}
    
    return injected_frames

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
