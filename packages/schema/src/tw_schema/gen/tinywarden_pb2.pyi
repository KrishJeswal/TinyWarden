from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MsgType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MSG_TYPE_UNSPECIFIED: _ClassVar[MsgType]
    MSG_TYPE_RECORD: _ClassVar[MsgType]
    MSG_TYPE_ALERT: _ClassVar[MsgType]
    MSG_TYPE_NODE_EVENT: _ClassVar[MsgType]
    MSG_TYPE_COMMAND: _ClassVar[MsgType]

class Sensor(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SENSOR_UNSPECIFIED: _ClassVar[Sensor]
    SENSOR_T1_AHT20: _ClassVar[Sensor]
    SENSOR_T1_BMP280: _ClassVar[Sensor]
    SENSOR_T2_DHT22: _ClassVar[Sensor]
    SENSOR_T3_AHT30: _ClassVar[Sensor]
    SENSOR_LUX1: _ClassVar[Sensor]
    SENSOR_LUX2: _ClassVar[Sensor]

class AlertKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ALERT_KIND_UNSPECIFIED: _ClassVar[AlertKind]
    ALERT_KIND_EXCURSION_WARM: _ClassVar[AlertKind]
    ALERT_KIND_EXCURSION_FREEZE: _ClassVar[AlertKind]
    ALERT_KIND_DEGRADED: _ClassVar[AlertKind]
    ALERT_KIND_MONITORING_LOST: _ClassVar[AlertKind]
    ALERT_KIND_CAUSE: _ClassVar[AlertKind]

class AlertState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ALERT_STATE_UNSPECIFIED: _ClassVar[AlertState]
    ALERT_STATE_RAISED: _ClassVar[AlertState]
    ALERT_STATE_CLEARED: _ClassVar[AlertState]

class Cause(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CAUSE_UNSPECIFIED: _ClassVar[Cause]
    CAUSE_NORMAL: _ClassVar[Cause]
    CAUSE_REAL_WARM: _ClassVar[Cause]
    CAUSE_REAL_COLD: _ClassVar[Cause]
    CAUSE_DOOR: _ClassVar[Cause]
    CAUSE_STUCK_DROPOUT: _ClassVar[Cause]
    CAUSE_SPIKE_NOISE: _ClassVar[Cause]
    CAUSE_DRIFT: _ClassVar[Cause]
    CAUSE_INTRUSION: _ClassVar[Cause]
    CAUSE_BENIGN: _ClassVar[Cause]
    CAUSE_UNKNOWN: _ClassVar[Cause]

class NodeEventKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NODE_EVENT_KIND_UNSPECIFIED: _ClassVar[NodeEventKind]
    NODE_EVENT_KIND_BOOT: _ClassVar[NodeEventKind]
    NODE_EVENT_KIND_SHIM_ONSET: _ClassVar[NodeEventKind]
    NODE_EVENT_KIND_SHIM_END: _ClassVar[NodeEventKind]
    NODE_EVENT_KIND_INJECT_ONSET: _ClassVar[NodeEventKind]
    NODE_EVENT_KIND_INJECT_END: _ClassVar[NodeEventKind]
    NODE_EVENT_KIND_COMMAND_REJECTED: _ClassVar[NodeEventKind]
    NODE_EVENT_KIND_OTA_RESULT: _ClassVar[NodeEventKind]
    NODE_EVENT_KIND_CALIBRATION_APPLIED: _ClassVar[NodeEventKind]

class ShimMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SHIM_MODE_UNSPECIFIED: _ClassVar[ShimMode]
    SHIM_MODE_NOOP: _ClassVar[ShimMode]
    SHIM_MODE_STUCK: _ClassVar[ShimMode]
    SHIM_MODE_DROPOUT: _ClassVar[ShimMode]
    SHIM_MODE_SPIKE: _ClassVar[ShimMode]
    SHIM_MODE_NOISE: _ClassVar[ShimMode]
    SHIM_MODE_DRIFT: _ClassVar[ShimMode]

class InjectLine(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INJECT_LINE_UNSPECIFIED: _ClassVar[InjectLine]
    INJECT_LINE_SDA_LOW: _ClassVar[InjectLine]
    INJECT_LINE_SCL_LOW: _ClassVar[InjectLine]
    INJECT_LINE_SLOW_EDGES: _ClassVar[InjectLine]
    INJECT_LINE_DHT_BROWNOUT: _ClassVar[InjectLine]
    INJECT_LINE_HEATER: _ClassVar[InjectLine]
MSG_TYPE_UNSPECIFIED: MsgType
MSG_TYPE_RECORD: MsgType
MSG_TYPE_ALERT: MsgType
MSG_TYPE_NODE_EVENT: MsgType
MSG_TYPE_COMMAND: MsgType
SENSOR_UNSPECIFIED: Sensor
SENSOR_T1_AHT20: Sensor
SENSOR_T1_BMP280: Sensor
SENSOR_T2_DHT22: Sensor
SENSOR_T3_AHT30: Sensor
SENSOR_LUX1: Sensor
SENSOR_LUX2: Sensor
ALERT_KIND_UNSPECIFIED: AlertKind
ALERT_KIND_EXCURSION_WARM: AlertKind
ALERT_KIND_EXCURSION_FREEZE: AlertKind
ALERT_KIND_DEGRADED: AlertKind
ALERT_KIND_MONITORING_LOST: AlertKind
ALERT_KIND_CAUSE: AlertKind
ALERT_STATE_UNSPECIFIED: AlertState
ALERT_STATE_RAISED: AlertState
ALERT_STATE_CLEARED: AlertState
CAUSE_UNSPECIFIED: Cause
CAUSE_NORMAL: Cause
CAUSE_REAL_WARM: Cause
CAUSE_REAL_COLD: Cause
CAUSE_DOOR: Cause
CAUSE_STUCK_DROPOUT: Cause
CAUSE_SPIKE_NOISE: Cause
CAUSE_DRIFT: Cause
CAUSE_INTRUSION: Cause
CAUSE_BENIGN: Cause
CAUSE_UNKNOWN: Cause
NODE_EVENT_KIND_UNSPECIFIED: NodeEventKind
NODE_EVENT_KIND_BOOT: NodeEventKind
NODE_EVENT_KIND_SHIM_ONSET: NodeEventKind
NODE_EVENT_KIND_SHIM_END: NodeEventKind
NODE_EVENT_KIND_INJECT_ONSET: NodeEventKind
NODE_EVENT_KIND_INJECT_END: NodeEventKind
NODE_EVENT_KIND_COMMAND_REJECTED: NodeEventKind
NODE_EVENT_KIND_OTA_RESULT: NodeEventKind
NODE_EVENT_KIND_CALIBRATION_APPLIED: NodeEventKind
SHIM_MODE_UNSPECIFIED: ShimMode
SHIM_MODE_NOOP: ShimMode
SHIM_MODE_STUCK: ShimMode
SHIM_MODE_DROPOUT: ShimMode
SHIM_MODE_SPIKE: ShimMode
SHIM_MODE_NOISE: ShimMode
SHIM_MODE_DRIFT: ShimMode
INJECT_LINE_UNSPECIFIED: InjectLine
INJECT_LINE_SDA_LOW: InjectLine
INJECT_LINE_SCL_LOW: InjectLine
INJECT_LINE_SLOW_EDGES: InjectLine
INJECT_LINE_DHT_BROWNOUT: InjectLine
INJECT_LINE_HEATER: InjectLine

class Envelope(_message.Message):
    __slots__ = ("body", "mac", "type")
    BODY_FIELD_NUMBER: _ClassVar[int]
    MAC_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    body: bytes
    mac: bytes
    type: MsgType
    def __init__(self, body: _Optional[bytes] = ..., mac: _Optional[bytes] = ..., type: _Optional[_Union[MsgType, str]] = ...) -> None: ...

class Sensors(_message.Message):
    __slots__ = ("t1", "rh1", "t1_bmp", "p1", "t2", "rh2", "t2_fresh", "t3", "rh3", "lux1", "lux2")
    T1_FIELD_NUMBER: _ClassVar[int]
    RH1_FIELD_NUMBER: _ClassVar[int]
    T1_BMP_FIELD_NUMBER: _ClassVar[int]
    P1_FIELD_NUMBER: _ClassVar[int]
    T2_FIELD_NUMBER: _ClassVar[int]
    RH2_FIELD_NUMBER: _ClassVar[int]
    T2_FRESH_FIELD_NUMBER: _ClassVar[int]
    T3_FIELD_NUMBER: _ClassVar[int]
    RH3_FIELD_NUMBER: _ClassVar[int]
    LUX1_FIELD_NUMBER: _ClassVar[int]
    LUX2_FIELD_NUMBER: _ClassVar[int]
    t1: float
    rh1: float
    t1_bmp: float
    p1: float
    t2: float
    rh2: float
    t2_fresh: bool
    t3: float
    rh3: float
    lux1: float
    lux2: float
    def __init__(self, t1: _Optional[float] = ..., rh1: _Optional[float] = ..., t1_bmp: _Optional[float] = ..., p1: _Optional[float] = ..., t2: _Optional[float] = ..., rh2: _Optional[float] = ..., t2_fresh: _Optional[bool] = ..., t3: _Optional[float] = ..., rh3: _Optional[float] = ..., lux1: _Optional[float] = ..., lux2: _Optional[float] = ...) -> None: ...

class Health(_message.Message):
    __slots__ = ("lat_aht20_us", "lat_bmp280_us", "lat_lux1_us", "lat_lux2_us", "lat_aht30_us", "lat_dht22_us", "bus0_errors", "bus1_errors", "dht_errors", "crc_errors", "cpu_pct", "heap_free", "heap_min")
    LAT_AHT20_US_FIELD_NUMBER: _ClassVar[int]
    LAT_BMP280_US_FIELD_NUMBER: _ClassVar[int]
    LAT_LUX1_US_FIELD_NUMBER: _ClassVar[int]
    LAT_LUX2_US_FIELD_NUMBER: _ClassVar[int]
    LAT_AHT30_US_FIELD_NUMBER: _ClassVar[int]
    LAT_DHT22_US_FIELD_NUMBER: _ClassVar[int]
    BUS0_ERRORS_FIELD_NUMBER: _ClassVar[int]
    BUS1_ERRORS_FIELD_NUMBER: _ClassVar[int]
    DHT_ERRORS_FIELD_NUMBER: _ClassVar[int]
    CRC_ERRORS_FIELD_NUMBER: _ClassVar[int]
    CPU_PCT_FIELD_NUMBER: _ClassVar[int]
    HEAP_FREE_FIELD_NUMBER: _ClassVar[int]
    HEAP_MIN_FIELD_NUMBER: _ClassVar[int]
    lat_aht20_us: int
    lat_bmp280_us: int
    lat_lux1_us: int
    lat_lux2_us: int
    lat_aht30_us: int
    lat_dht22_us: int
    bus0_errors: int
    bus1_errors: int
    dht_errors: int
    crc_errors: int
    cpu_pct: int
    heap_free: int
    heap_min: int
    def __init__(self, lat_aht20_us: _Optional[int] = ..., lat_bmp280_us: _Optional[int] = ..., lat_lux1_us: _Optional[int] = ..., lat_lux2_us: _Optional[int] = ..., lat_aht30_us: _Optional[int] = ..., lat_dht22_us: _Optional[int] = ..., bus0_errors: _Optional[int] = ..., bus1_errors: _Optional[int] = ..., dht_errors: _Optional[int] = ..., crc_errors: _Optional[int] = ..., cpu_pct: _Optional[int] = ..., heap_free: _Optional[int] = ..., heap_min: _Optional[int] = ...) -> None: ...

class Network(_message.Message):
    __slots__ = ("rx_packets", "tx_packets", "dropped_packets", "syn_received", "puback_rtt_ms", "reconnects", "outbox_len", "rssi_dbm", "queue_len", "queue_drops")
    RX_PACKETS_FIELD_NUMBER: _ClassVar[int]
    TX_PACKETS_FIELD_NUMBER: _ClassVar[int]
    DROPPED_PACKETS_FIELD_NUMBER: _ClassVar[int]
    SYN_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    PUBACK_RTT_MS_FIELD_NUMBER: _ClassVar[int]
    RECONNECTS_FIELD_NUMBER: _ClassVar[int]
    OUTBOX_LEN_FIELD_NUMBER: _ClassVar[int]
    RSSI_DBM_FIELD_NUMBER: _ClassVar[int]
    QUEUE_LEN_FIELD_NUMBER: _ClassVar[int]
    QUEUE_DROPS_FIELD_NUMBER: _ClassVar[int]
    rx_packets: int
    tx_packets: int
    dropped_packets: int
    syn_received: int
    puback_rtt_ms: int
    reconnects: int
    outbox_len: int
    rssi_dbm: int
    queue_len: int
    queue_drops: int
    def __init__(self, rx_packets: _Optional[int] = ..., tx_packets: _Optional[int] = ..., dropped_packets: _Optional[int] = ..., syn_received: _Optional[int] = ..., puback_rtt_ms: _Optional[int] = ..., reconnects: _Optional[int] = ..., outbox_len: _Optional[int] = ..., rssi_dbm: _Optional[int] = ..., queue_len: _Optional[int] = ..., queue_drops: _Optional[int] = ...) -> None: ...

class Record(_message.Message):
    __slots__ = ("node_id", "boot_id", "seq", "node_ms", "fw_ver", "schema_hash", "cal_id", "sensors", "health", "network")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    BOOT_ID_FIELD_NUMBER: _ClassVar[int]
    SEQ_FIELD_NUMBER: _ClassVar[int]
    NODE_MS_FIELD_NUMBER: _ClassVar[int]
    FW_VER_FIELD_NUMBER: _ClassVar[int]
    SCHEMA_HASH_FIELD_NUMBER: _ClassVar[int]
    CAL_ID_FIELD_NUMBER: _ClassVar[int]
    SENSORS_FIELD_NUMBER: _ClassVar[int]
    HEALTH_FIELD_NUMBER: _ClassVar[int]
    NETWORK_FIELD_NUMBER: _ClassVar[int]
    node_id: int
    boot_id: int
    seq: int
    node_ms: int
    fw_ver: int
    schema_hash: int
    cal_id: int
    sensors: Sensors
    health: Health
    network: Network
    def __init__(self, node_id: _Optional[int] = ..., boot_id: _Optional[int] = ..., seq: _Optional[int] = ..., node_ms: _Optional[int] = ..., fw_ver: _Optional[int] = ..., schema_hash: _Optional[int] = ..., cal_id: _Optional[int] = ..., sensors: _Optional[_Union[Sensors, _Mapping]] = ..., health: _Optional[_Union[Health, _Mapping]] = ..., network: _Optional[_Union[Network, _Mapping]] = ...) -> None: ...

class Alert(_message.Message):
    __slots__ = ("node_id", "boot_id", "seq", "node_ms", "kind", "state", "cause", "confidence", "excluded_sensors", "model_version", "record_seq")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    BOOT_ID_FIELD_NUMBER: _ClassVar[int]
    SEQ_FIELD_NUMBER: _ClassVar[int]
    NODE_MS_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    CAUSE_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    EXCLUDED_SENSORS_FIELD_NUMBER: _ClassVar[int]
    MODEL_VERSION_FIELD_NUMBER: _ClassVar[int]
    RECORD_SEQ_FIELD_NUMBER: _ClassVar[int]
    node_id: int
    boot_id: int
    seq: int
    node_ms: int
    kind: AlertKind
    state: AlertState
    cause: Cause
    confidence: float
    excluded_sensors: int
    model_version: int
    record_seq: int
    def __init__(self, node_id: _Optional[int] = ..., boot_id: _Optional[int] = ..., seq: _Optional[int] = ..., node_ms: _Optional[int] = ..., kind: _Optional[_Union[AlertKind, str]] = ..., state: _Optional[_Union[AlertState, str]] = ..., cause: _Optional[_Union[Cause, str]] = ..., confidence: _Optional[float] = ..., excluded_sensors: _Optional[int] = ..., model_version: _Optional[int] = ..., record_seq: _Optional[int] = ...) -> None: ...

class NodeEvent(_message.Message):
    __slots__ = ("node_id", "boot_id", "node_ms", "kind", "command_counter", "detail", "seq")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    BOOT_ID_FIELD_NUMBER: _ClassVar[int]
    NODE_MS_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    COMMAND_COUNTER_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    SEQ_FIELD_NUMBER: _ClassVar[int]
    node_id: int
    boot_id: int
    node_ms: int
    kind: NodeEventKind
    command_counter: int
    detail: int
    seq: int
    def __init__(self, node_id: _Optional[int] = ..., boot_id: _Optional[int] = ..., node_ms: _Optional[int] = ..., kind: _Optional[_Union[NodeEventKind, str]] = ..., command_counter: _Optional[int] = ..., detail: _Optional[int] = ..., seq: _Optional[int] = ...) -> None: ...

class ShimCommand(_message.Message):
    __slots__ = ("sensor", "mode", "delay_ms", "duration_ms", "magnitude")
    SENSOR_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    DELAY_MS_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    MAGNITUDE_FIELD_NUMBER: _ClassVar[int]
    sensor: Sensor
    mode: ShimMode
    delay_ms: int
    duration_ms: int
    magnitude: float
    def __init__(self, sensor: _Optional[_Union[Sensor, str]] = ..., mode: _Optional[_Union[ShimMode, str]] = ..., delay_ms: _Optional[int] = ..., duration_ms: _Optional[int] = ..., magnitude: _Optional[float] = ...) -> None: ...

class InjectCommand(_message.Message):
    __slots__ = ("target_node", "line", "delay_ms", "duration_ms")
    TARGET_NODE_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    DELAY_MS_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    target_node: int
    line: InjectLine
    delay_ms: int
    duration_ms: int
    def __init__(self, target_node: _Optional[int] = ..., line: _Optional[_Union[InjectLine, str]] = ..., delay_ms: _Optional[int] = ..., duration_ms: _Optional[int] = ...) -> None: ...

class OtaCommand(_message.Message):
    __slots__ = ("url", "size", "sha256", "bundle_version", "schema_hash")
    URL_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    SHA256_FIELD_NUMBER: _ClassVar[int]
    BUNDLE_VERSION_FIELD_NUMBER: _ClassVar[int]
    SCHEMA_HASH_FIELD_NUMBER: _ClassVar[int]
    url: str
    size: int
    sha256: bytes
    bundle_version: int
    schema_hash: int
    def __init__(self, url: _Optional[str] = ..., size: _Optional[int] = ..., sha256: _Optional[bytes] = ..., bundle_version: _Optional[int] = ..., schema_hash: _Optional[int] = ...) -> None: ...

class SensorCalibration(_message.Message):
    __slots__ = ("sensor", "offset", "gain")
    SENSOR_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    GAIN_FIELD_NUMBER: _ClassVar[int]
    sensor: Sensor
    offset: float
    gain: float
    def __init__(self, sensor: _Optional[_Union[Sensor, str]] = ..., offset: _Optional[float] = ..., gain: _Optional[float] = ...) -> None: ...

class CalibrateCommand(_message.Message):
    __slots__ = ("cal_id", "sensors")
    CAL_ID_FIELD_NUMBER: _ClassVar[int]
    SENSORS_FIELD_NUMBER: _ClassVar[int]
    cal_id: int
    sensors: _containers.RepeatedCompositeFieldContainer[SensorCalibration]
    def __init__(self, cal_id: _Optional[int] = ..., sensors: _Optional[_Iterable[_Union[SensorCalibration, _Mapping]]] = ...) -> None: ...

class Command(_message.Message):
    __slots__ = ("target", "counter", "shim", "inject", "ota", "calibrate")
    TARGET_FIELD_NUMBER: _ClassVar[int]
    COUNTER_FIELD_NUMBER: _ClassVar[int]
    SHIM_FIELD_NUMBER: _ClassVar[int]
    INJECT_FIELD_NUMBER: _ClassVar[int]
    OTA_FIELD_NUMBER: _ClassVar[int]
    CALIBRATE_FIELD_NUMBER: _ClassVar[int]
    target: int
    counter: int
    shim: ShimCommand
    inject: InjectCommand
    ota: OtaCommand
    calibrate: CalibrateCommand
    def __init__(self, target: _Optional[int] = ..., counter: _Optional[int] = ..., shim: _Optional[_Union[ShimCommand, _Mapping]] = ..., inject: _Optional[_Union[InjectCommand, _Mapping]] = ..., ota: _Optional[_Union[OtaCommand, _Mapping]] = ..., calibrate: _Optional[_Union[CalibrateCommand, _Mapping]] = ...) -> None: ...
