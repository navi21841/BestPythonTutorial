# ============================================================
# TOPIC 22: PSUTIL — System Monitoring
# ============================================================
# psutil (process and system utilities) provides information
# about running processes, CPU, memory, disks, networks, and more.
# Install: pip install psutil
# ============================================================

# Note: Install psutil first: pip install psutil
try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False
    print("psutil not installed. Run: pip install psutil")

if PSUTIL_AVAILABLE:
    # ------------------------------------------------------------
    # 22.1 CPU INFORMATION
    # ------------------------------------------------------------

    # CPU count:
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Logical cores: {psutil.cpu_count(logical=True)}")

    # CPU usage:
    print(f"CPU usage: {psutil.cpu_percent(interval=1)}%")

    # Per-CPU usage:
    print(f"Per-CPU: {psutil.cpu_percent(interval=1, percpu=True)}")

    # CPU frequency:
    freq = psutil.cpu_freq()
    if freq:
        print(f"Current freq: {freq.current} MHz")

    # ------------------------------------------------------------
    # 22.2 MEMORY INFORMATION
    # ------------------------------------------------------------

    # Virtual memory:
    mem = psutil.virtual_memory()
    print(f"\nTotal memory: {mem.total / (1024**3):.2f} GB")
    print(f"Available: {mem.available / (1024**3):.2f} GB")
    print(f"Used: {mem.used / (1024**3):.2f} GB")
    print(f"Percentage: {mem.percent}%")

    # Swap memory:
    swap = psutil.swap_memory()
    print(f"Swap total: {swap.total / (1024**3):.2f} GB")
    print(f"Swap used: {swap.used / (1024**3):.2f} GB")

    # ------------------------------------------------------------
    # 22.3 DISK INFORMATION
    # ------------------------------------------------------------

    # Disk partitions:
    print("\nDisk partitions:")
    for part in psutil.disk_partitions():
        print(f"  {part.device} ({part.mountpoint})")

    # Disk usage:
    disk = psutil.disk_usage("/")
    print(f"\nDisk total: {disk.total / (1024**3):.2f} GB")
    print(f"Disk used: {disk.used / (1024**3):.2f} GB")
    print(f"Disk free: {disk.free / (1024**3):.2f} GB")

    # Disk I/O:
    disk_io = psutil.disk_io_counters()
    print(f"Read bytes: {disk_io.read_bytes / (1024**2):.2f} MB")
    print(f"Write bytes: {disk_io.write_bytes / (1024**2):.2f} MB")

    # ------------------------------------------------------------
    # 22.4 NETWORK INFORMATION
    # ------------------------------------------------------------

    # Network interfaces:
    print("\nNetwork interfaces:")
    for name, addrs in psutil.net_if_addrs().items():
        for addr in addrs:
            if addr.family == socket.AF_INET:
                print(f"  {name}: {addr.address}")

    # Network I/O:
    net_io = psutil.net_io_counters()
    print(f"\nBytes sent: {net_io.bytes_sent / (1024**2):.2f} MB")
    print(f"Bytes received: {net_io.bytes_recv / (1024**2):.2f} MB")

    # ------------------------------------------------------------
    # 22.5 PROCESS INFORMATION
    # ------------------------------------------------------------

    # Current process:
    proc = psutil.Process()
    print(f"\nCurrent PID: {proc.pid}")
    print(f"Process name: {proc.name()}")
    print(f"CPU usage: {proc.cpu_percent()}%")
    print(f"Memory usage: {proc.memory_info().rss / (1024**2):.2f} MB")

    # List all processes:
    print("\nTop 5 processes by memory:")
    processes = []
    for p in psutil.process_iter(["pid", "name", "memory_percent"]):
        try:
            processes.append(p.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    processes.sort(key=lambda x: x.get("memory_percent", 0), reverse=True)
    for p in processes[:5]:
        print(f"  PID {p['pid']}: {p['name']} ({p.get('memory_percent', 0):.1f}%)")

    # ------------------------------------------------------------
    # 22.6 SYSTEM INFORMATION
    # ------------------------------------------------------------

    # Boot time:
    from datetime import datetime
    boot_time = datetime.fromtimestamp(psutil.boot_time())
    print(f"\nBoot time: {boot_time}")

    # Users:
    users = psutil.users()
    print(f"Logged in users: {len(users)}")
    for user in users:
        print(f"  {user.name} from {user.host}")

    # ------------------------------------------------------------
    # 22.7 PRACTICAL MONITORING
    # ------------------------------------------------------------

    def get_system_status():
        """Get a snapshot of system status."""
        return {
            "cpu_percent": psutil.cpu_percent(interval=1),
            "memory_percent": psutil.virtual_memory().percent,
            "disk_percent": psutil.disk_usage("/").percent,
            "process_count": len(psutil.pids()),
        }

    status = get_system_status()
    print(f"\nSystem Status: {status}")

    # Alert on high usage:
    def check_alerts():
        """Check for high resource usage."""
        alerts = []
        if psutil.cpu_percent(interval=1) > 90:
            alerts.append("CPU usage is critical!")
        if psutil.virtual_memory().percent > 90:
            alerts.append("Memory usage is critical!")
        if psutil.disk_usage("/").percent > 90:
            alerts.append("Disk usage is critical!")
        return alerts

    alerts = check_alerts()
    if alerts:
        for alert in alerts:
            print(f"ALERT: {alert}")
    else:
        print("System is healthy")
