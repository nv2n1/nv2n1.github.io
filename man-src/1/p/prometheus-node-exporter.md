---
title: "prometheus-node-exporter(1)"
name: "prometheus-node-exporter"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prometheus-node-exporter/"
description: "prometheus-node-exporter – Prometheus exporter for machine metrics"
---

<p>prometheus-node-exporter – Prometheus exporter for machine metrics</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>prometheus-node-exporter [&lt;flags&gt;]</b></dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show context-sensitive help (also try --help-long and --help-man).</dd> 
<dt><b>--collector.arp.device-include=COLLECTOR.ARP.DEVICE-INCLUDE</b></dt> 
<dd>Regexp of arp devices to include (mutually exclusive to device-exclude).</dd> 
<dt><b>--collector.arp.device-exclude=COLLECTOR.ARP.DEVICE-EXCLUDE</b></dt> 
<dd>Regexp of arp devices to exclude (mutually exclusive to device-include).</dd> 
<dt><b>--collector.arp.netlink</b></dt> 
<dd>Use netlink to gather stats instead of /proc/net/arp.</dd> 
<dt><b>--collector.bcache.priorityStats</b></dt> 
<dd>Expose expensive priority stats.</dd> 
<dt><b>--collector.cpu.guest</b></dt> 
<dd>Enables metric node_cpu_guest_seconds_total</dd> 
<dt><b>--collector.cpu.info</b></dt> 
<dd>Enables metric cpu_info</dd> 
<dt><b>--collector.cpu.info.flags-include=COLLECTOR.CPU.INFO.FLAGS-INCLUDE</b></dt> 
<dd>Filter the `flags` field in cpuInfo with a value that must be a regular expression</dd> 
<dt><b>--collector.cpu.info.bugs-include=COLLECTOR.CPU.INFO.BUGS-INCLUDE</b></dt> 
<dd>Filter the `bugs` field in cpuInfo with a value that must be a regular expression</dd> 
<dt><b>--collector.diskstats.device-exclude</b></dt> 
<dd>Regexp of diskstats devices to exclude (mutually exclusive to device-include).</dd> 
<dt><b>--collector.diskstats.device-include=COLLECTOR.DISKSTATS.DEVICE-INCLUDE</b></dt> 
<dd>Regexp of diskstats devices to include (mutually exclusive to device-exclude).</dd> 
<dt><b>--collector.ethtool.device-include=COLLECTOR.ETHTOOL.DEVICE-INCLUDE</b></dt> 
<dd>Regexp of ethtool devices to include (mutually exclusive to device-exclude).</dd> 
<dt><b>--collector.ethtool.device-exclude=COLLECTOR.ETHTOOL.DEVICE-EXCLUDE</b></dt> 
<dd>Regexp of ethtool devices to exclude (mutually exclusive to device-include).</dd> 
<dt><b>--collector.ethtool.metrics-include</b></dt> 
<dd>Regexp of ethtool stats to include.</dd> 
<dt><b>--collector.filesystem.mount-points-exclude</b></dt> 
<dd>Regexp of mount points to exclude for filesystem collector. (mutually exclusive to mount-points-include)</dd> 
<dt><b>--collector.filesystem.mount-points-include=COLLECTOR.FILESYSTEM.MOUNT-POINTS-INCLUDE</b></dt> 
<dd>Regexp of mount points to include for filesystem collector. (mutually exclusive to mount-points-exclude)</dd> 
<dt><b>--collector.filesystem.fs-types-exclude</b></dt> 
<dd>Regexp of filesystem types to exclude for filesystem collector. (mutually exclusive to fs-types-include)</dd> 
<dt><b>--collector.filesystem.fs-types-include=COLLECTOR.FILESYSTEM.FS-TYPES-INCLUDE</b></dt> 
<dd>Regexp of filesystem types to exclude for filesystem collector. (mutually exclusive to fs-types-exclude)</dd> 
<dt><b>--collector.hwmon.chip-include=COLLECTOR.HWMON.CHIP-INCLUDE</b></dt> 
<dd>Regexp of hwmon chip to include (mutually exclusive to device-exclude).</dd> 
<dt><b>--collector.hwmon.chip-exclude=COLLECTOR.HWMON.CHIP-EXCLUDE</b></dt> 
<dd>Regexp of hwmon chip to exclude (mutually exclusive to device-include).</dd> 
<dt><b>--collector.hwmon.sensor-include=COLLECTOR.HWMON.SENSOR-INCLUDE</b></dt> 
<dd>Regexp of hwmon sensor to include (mutually exclusive to sensor-exclude).</dd> 
<dt><b>--collector.hwmon.sensor-exclude=COLLECTOR.HWMON.SENSOR-EXCLUDE</b></dt> 
<dd>Regexp of hwmon sensor to exclude (mutually exclusive to sensor-include).</dd> 
<dt><b>--collector.interrupts.name-include=COLLECTOR.INTERRUPTS.NAME-INCLUDE</b></dt> 
<dd>Regexp of interrupts name to include (mutually exclusive to --collector.interrupts.name-exclude).</dd> 
<dt><b>--collector.interrupts.name-exclude=COLLECTOR.INTERRUPTS.NAME-EXCLUDE</b></dt> 
<dd>Regexp of interrupts name to exclude (mutually exclusive to --collector.interrupts.name-include).</dd> 
<dt><b>--collector.interrupts.include-zeros</b></dt> 
<dd>Include interrupts that have a zero value</dd> 
<dt><b>--collector.ipvs.backend-labels</b></dt> 
<dd>Comma separated list for IPVS backend stats labels.</dd> 
<dt><b>--collector.netclass.ignored-devices</b></dt> 
<dd>Regexp of net devices to ignore for netclass collector.</dd> 
<dt><b>--collector.netclass.ignore-invalid-speed</b></dt> 
<dd>Ignore devices where the speed is invalid. This will be the default behavior in 2.x.</dd> 
<dt><b>--collector.netclass.netlink</b></dt> 
<dd>Use netlink to gather stats instead of /proc/net/dev.</dd> 
<dt><b>--collector.netclass_rtnl.with-stats</b></dt> 
<dd>Expose the statistics for each network device, replacing netdev collector.</dd> 
<dt><b>--collector.netdev.device-include=COLLECTOR.NETDEV.DEVICE-INCLUDE</b></dt> 
<dd>Regexp of net devices to include (mutually exclusive to device-exclude).</dd> 
<dt><b>--collector.netdev.device-exclude=COLLECTOR.NETDEV.DEVICE-EXCLUDE</b></dt> 
<dd>Regexp of net devices to exclude (mutually exclusive to device-include).</dd> 
<dt><b>--collector.netdev.address-info</b></dt> 
<dd>Collect address-info for every device</dd> 
<dt><b>--collector.netdev.enable-detailed-metrics</b></dt> 
<dd>Use (incompatible) metric names that provide more detailed stats on Linux</dd> 
<dt><b>--collector.netdev.netlink</b></dt> 
<dd>Use netlink to gather stats instead of /proc/net/dev.</dd> 
<dt><b>--collector.netdev.label-ifalias</b></dt> 
<dd>Add ifAlias label</dd> 
<dt><b>--collector.netstat.fields</b></dt> 
<dd>Regexp of fields to return for netstat collector.</dd> 
<dt><b>--collector.ntp.server</b></dt> 
<dd>NTP server to use for ntp collector</dd> 
<dt><b>--collector.ntp.server-port=123</b></dt> 
<dd>UDP port number to connect to on NTP server</dd> 
<dt><b>--collector.ntp.protocol-version=4</b></dt> 
<dd>NTP protocol version</dd> 
<dt><b>--collector.ntp.server-is-local</b></dt> 
<dd>Certify that collector.ntp.server address is not a public ntp server</dd> 
<dt><b>--collector.ntp.ip-ttl=1</b></dt> 
<dd>IP TTL to use while sending NTP query</dd> 
<dt><b>--collector.ntp.max-distance=3.46608s</b></dt> 
<dd>Max accumulated distance to the root</dd> 
<dt><b>--collector.ntp.local-offset-tolerance=1ms</b></dt> 
<dd>Offset between local clock and local ntpd time to tolerate</dd> 
<dt><b>--path.procfs</b></dt> 
<dd>procfs mountpoint.</dd> 
<dt><b>--path.sysfs</b></dt> 
<dd>sysfs mountpoint.</dd> 
<dt><b>--path.rootfs</b></dt> 
<dd>rootfs mountpoint.</dd> 
<dt><b>--path.udev.data</b></dt> 
<dd>udev data path.</dd> 
<dt><b>--collector.pcidevice.idsfile=COLLECTOR.PCIDEVICE.IDSFILE</b></dt> 
<dd>Path to pci.ids file to use for PCI device identification.</dd> 
<dt><b>--collector.pcidevice.names</b></dt> 
<dd>Enable PCI device name resolution (requires pci.ids file).</dd> 
<dt><b>--collector.perf.cpus</b></dt> 
<dd>List of CPUs from which perf metrics should be collected</dd> 
<dt><b>--collector.perf.tracepoint=COLLECTOR.PERF.TRACEPOINT</b></dt> 
<dd>perf tracepoint that should be collected</dd> 
<dt><b>--collector.perf.disable-hardware-profilers</b></dt> 
<dd>disable perf hardware profilers</dd> 
<dt><b>--collector.perf.hardware-profilers=COLLECTOR.PERF.HARDWARE-PROFILERS</b></dt> 
<dd>perf hardware profilers that should be collected</dd> 
<dt><b>--collector.perf.disable-software-profilers</b></dt> 
<dd>disable perf software profilers</dd> 
<dt><b>--collector.perf.software-profilers=COLLECTOR.PERF.SOFTWARE-PROFILERS</b></dt> 
<dd>perf software profilers that should be collected</dd> 
<dt><b>--collector.perf.disable-cache-profilers</b></dt> 
<dd>disable perf cache profilers</dd> 
<dt><b>--collector.perf.cache-profilers=COLLECTOR.PERF.CACHE-PROFILERS</b></dt> 
<dd>perf cache profilers that should be collected</dd> 
<dt><b>--collector.powersupply.ignored-supplies</b></dt> 
<dd>Regexp of power supplies to ignore for powersupplyclass collector.</dd> 
<dt><b>--collector.qdisc.fixtures</b></dt> 
<dd>test fixtures to use for qdisc collector end-to-end testing</dd> 
<dt><b>--collector.qdisc.device-include=COLLECTOR.QDISC.DEVICE-INCLUDE</b></dt> 
<dd>Regexp of qdisc devices to include (mutually exclusive to device-exclude).</dd> 
<dt><b>--collector.qdisc.device-exclude=COLLECTOR.QDISC.DEVICE-EXCLUDE</b></dt> 
<dd>Regexp of qdisc devices to exclude (mutually exclusive to device-include).</dd> 
<dt><b>--collector.rapl.enable-zone-label</b></dt> 
<dd>Enables service unit metric unit_start_time_seconds</dd> 
<dt><b>--collector.runit.servicedir</b></dt> 
<dd>Path to runit service directory.</dd> 
<dt><b>--collector.slabinfo.slabs-include</b></dt> 
<dd>Regexp of slabs to include in slabinfo collector.</dd> 
<dt><b>--collector.slabinfo.slabs-exclude</b></dt> 
<dd>Regexp of slabs to exclude in slabinfo collector.</dd> 
<dt><b>--collector.stat.softirq</b></dt> 
<dd>Export softirq calls per vector</dd> 
<dt><b>--collector.supervisord.url</b></dt> 
<dd>XML RPC endpoint.</dd> 
<dt><b>--collector.sysctl.include=COLLECTOR.SYSCTL.INCLUDE</b></dt> 
<dd>Select sysctl metrics to include</dd> 
<dt><b>--collector.sysctl.include-info=COLLECTOR.SYSCTL.INCLUDE-INFO</b></dt> 
<dd>Select sysctl metrics to include as info metrics</dd> 
<dt><b>--collector.systemd.unit-include</b></dt> 
<dd>Regexp of systemd units to include. Units must both match include and not match exclude to be included.</dd> 
<dt><b>--collector.systemd.unit-exclude</b></dt> 
<dd>Regexp of systemd units to exclude. Units must both match include and not match exclude to be included.</dd> 
<dt><b>--collector.systemd.enable-task-metrics</b></dt> 
<dd>Enables service unit tasks metrics unit_tasks_current and unit_tasks_max</dd> 
<dt><b>--collector.systemd.enable-restarts-metrics</b></dt> 
<dd>Enables service unit metric service_restart_total</dd> 
<dt><b>--collector.systemd.enable-start-time-metrics</b></dt> 
<dd>Enables service unit metric unit_start_time_seconds</dd> 
<dt><b>--collector.tapestats.ignored-devices</b></dt> 
<dd>Regexp of devices to ignore for tapestats.</dd> 
<dt><b>--collector.textfile.directory=/var/lib/prometheus/node-exporter</b></dt> 
<dd>Directory to read text files with metrics from, supports glob matching. (repeatable)</dd> 
<dt><b>--collector.vmstat.fields</b></dt> 
<dd>Regexp of fields to return for vmstat collector.</dd> 
<dt><b>--collector.wifi.fixtures</b></dt> 
<dd>test fixtures to use for wifi collector metrics</dd> 
<dt><b>--collector.arp</b></dt> 
<dd>Enable the arp collector (default: enabled).</dd> 
<dt><b>--collector.bcache</b></dt> 
<dd>Enable the bcache collector (default: enabled).</dd> 
<dt><b>--collector.bcachefs</b></dt> 
<dd>Enable the bcachefs collector (default: enabled).</dd> 
<dt><b>--collector.bonding</b></dt> 
<dd>Enable the bonding collector (default: enabled).</dd> 
<dt><b>--collector.btrfs</b></dt> 
<dd>Enable the btrfs collector (default: enabled).</dd> 
<dt><b>--collector.buddyinfo</b></dt> 
<dd>Enable the buddyinfo collector (default: disabled).</dd> 
<dt><b>--collector.cgroups</b></dt> 
<dd>Enable the cgroups collector (default: disabled).</dd> 
<dt><b>--collector.conntrack</b></dt> 
<dd>Enable the conntrack collector (default: enabled).</dd> 
<dt><b>--collector.cpu</b></dt> 
<dd>Enable the cpu collector (default: enabled).</dd> 
<dt><b>--collector.cpu_vulnerabilities</b></dt> 
<dd>Enable the cpu_vulnerabilities collector (default: disabled).</dd> 
<dt><b>--collector.cpufreq</b></dt> 
<dd>Enable the cpufreq collector (default: enabled).</dd> 
<dt><b>--collector.diskstats</b></dt> 
<dd>Enable the diskstats collector (default: enabled).</dd> 
<dt><b>--collector.dmi</b></dt> 
<dd>Enable the dmi collector (default: enabled).</dd> 
<dt><b>--collector.drbd</b></dt> 
<dd>Enable the drbd collector (default: disabled).</dd> 
<dt><b>--collector.drm</b></dt> 
<dd>Enable the drm collector (default: disabled).</dd> 
<dt><b>--collector.edac</b></dt> 
<dd>Enable the edac collector (default: enabled).</dd> 
<dt><b>--collector.entropy</b></dt> 
<dd>Enable the entropy collector (default: enabled).</dd> 
<dt><b>--collector.ethtool</b></dt> 
<dd>Enable the ethtool collector (default: disabled).</dd> 
<dt><b>--collector.fibrechannel</b></dt> 
<dd>Enable the fibrechannel collector (default: enabled).</dd> 
<dt><b>--collector.filefd</b></dt> 
<dd>Enable the filefd collector (default: enabled).</dd> 
<dt><b>--collector.filesystem</b></dt> 
<dd>Enable the filesystem collector (default: enabled).</dd> 
<dt><b>--collector.hwmon</b></dt> 
<dd>Enable the hwmon collector (default: enabled).</dd> 
<dt><b>--collector.infiniband</b></dt> 
<dd>Enable the infiniband collector (default: enabled).</dd> 
<dt><b>--collector.interrupts</b></dt> 
<dd>Enable the interrupts collector (default: disabled).</dd> 
<dt><b>--collector.ipvs</b></dt> 
<dd>Enable the ipvs collector (default: enabled).</dd> 
<dt><b>--collector.kernel_hung</b></dt> 
<dd>Enable the kernel_hung collector (default: enabled).</dd> 
<dt><b>--collector.ksmd</b></dt> 
<dd>Enable the ksmd collector (default: disabled).</dd> 
<dt><b>--collector.lnstat</b></dt> 
<dd>Enable the lnstat collector (default: disabled).</dd> 
<dt><b>--collector.loadavg</b></dt> 
<dd>Enable the loadavg collector (default: enabled).</dd> 
<dt><b>--collector.logind</b></dt> 
<dd>Enable the logind collector (default: disabled).</dd> 
<dt><b>--collector.mdadm</b></dt> 
<dd>Enable the mdadm collector (default: enabled).</dd> 
<dt><b>--collector.meminfo</b></dt> 
<dd>Enable the meminfo collector (default: enabled).</dd> 
<dt><b>--collector.meminfo_numa</b></dt> 
<dd>Enable the meminfo_numa collector (default: disabled).</dd> 
<dt><b>--collector.mountstats</b></dt> 
<dd>Enable the mountstats collector (default: disabled).</dd> 
<dt><b>--collector.netclass</b></dt> 
<dd>Enable the netclass collector (default: enabled).</dd> 
<dt><b>--collector.netdev</b></dt> 
<dd>Enable the netdev collector (default: enabled).</dd> 
<dt><b>--collector.netstat</b></dt> 
<dd>Enable the netstat collector (default: enabled).</dd> 
<dt><b>--collector.network_route</b></dt> 
<dd>Enable the network_route collector (default: disabled).</dd> 
<dt><b>--collector.nfs</b></dt> 
<dd>Enable the nfs collector (default: enabled).</dd> 
<dt><b>--collector.nfsd</b></dt> 
<dd>Enable the nfsd collector (default: enabled).</dd> 
<dt><b>--collector.ntp</b></dt> 
<dd>Enable the ntp collector (default: disabled).</dd> 
<dt><b>--collector.nvme</b></dt> 
<dd>Enable the nvme collector (default: enabled).</dd> 
<dt><b>--collector.os</b></dt> 
<dd>Enable the os collector (default: enabled).</dd> 
<dt><b>--collector.pcidevice</b></dt> 
<dd>Enable the pcidevice collector (default: disabled).</dd> 
<dt><b>--collector.perf</b></dt> 
<dd>Enable the perf collector (default: disabled).</dd> 
<dt><b>--collector.powersupplyclass</b></dt> 
<dd>Enable the powersupplyclass collector (default: enabled).</dd> 
<dt><b>--collector.pressure</b></dt> 
<dd>Enable the pressure collector (default: enabled).</dd> 
<dt><b>--collector.processes</b></dt> 
<dd>Enable the processes collector (default: disabled).</dd> 
<dt><b>--collector.qdisc</b></dt> 
<dd>Enable the qdisc collector (default: disabled).</dd> 
<dt><b>--collector.rapl</b></dt> 
<dd>Enable the rapl collector (default: enabled).</dd> 
<dt><b>--collector.runit</b></dt> 
<dd>Enable the runit collector (default: disabled).</dd> 
<dt><b>--collector.schedstat</b></dt> 
<dd>Enable the schedstat collector (default: enabled).</dd> 
<dt><b>--collector.selinux</b></dt> 
<dd>Enable the selinux collector (default: enabled).</dd> 
<dt><b>--collector.slabinfo</b></dt> 
<dd>Enable the slabinfo collector (default: disabled).</dd> 
<dt><b>--collector.sockstat</b></dt> 
<dd>Enable the sockstat collector (default: enabled).</dd> 
<dt><b>--collector.softirqs</b></dt> 
<dd>Enable the softirqs collector (default: disabled).</dd> 
<dt><b>--collector.softnet</b></dt> 
<dd>Enable the softnet collector (default: enabled).</dd> 
<dt><b>--collector.stat</b></dt> 
<dd>Enable the stat collector (default: enabled).</dd> 
<dt><b>--collector.supervisord</b></dt> 
<dd>Enable the supervisord collector (default: disabled).</dd> 
<dt><b>--collector.swap</b></dt> 
<dd>Enable the swap collector (default: disabled).</dd> 
<dt><b>--collector.sysctl</b></dt> 
<dd>Enable the sysctl collector (default: disabled).</dd> 
<dt><b>--collector.systemd</b></dt> 
<dd>Enable the systemd collector (default: enabled).</dd> 
<dt><b>--collector.tapestats</b></dt> 
<dd>Enable the tapestats collector (default: enabled).</dd> 
<dt><b>--collector.tcpstat</b></dt> 
<dd>Enable the tcpstat collector (default: disabled).</dd> 
<dt><b>--collector.textfile</b></dt> 
<dd>Enable the textfile collector (default: enabled).</dd> 
<dt><b>--collector.thermal_zone</b></dt> 
<dd>Enable the thermal_zone collector (default: enabled).</dd> 
<dt><b>--collector.time</b></dt> 
<dd>Enable the time collector (default: enabled).</dd> 
<dt><b>--collector.timex</b></dt> 
<dd>Enable the timex collector (default: enabled).</dd> 
<dt><b>--collector.udp_queues</b></dt> 
<dd>Enable the udp_queues collector (default: enabled).</dd> 
<dt><b>--collector.uname</b></dt> 
<dd>Enable the uname collector (default: enabled).</dd> 
<dt><b>--collector.vmstat</b></dt> 
<dd>Enable the vmstat collector (default: enabled).</dd> 
<dt><b>--collector.watchdog</b></dt> 
<dd>Enable the watchdog collector (default: enabled).</dd> 
<dt><b>--collector.wifi</b></dt> 
<dd>Enable the wifi collector (default: disabled).</dd> 
<dt><b>--collector.xfrm</b></dt> 
<dd>Enable the xfrm collector (default: disabled).</dd> 
<dt><b>--collector.xfs</b></dt> 
<dd>Enable the xfs collector (default: enabled).</dd> 
<dt><b>--collector.zfs</b></dt> 
<dd>Enable the zfs collector (default: enabled).</dd> 
<dt><b>--collector.zoneinfo</b></dt> 
<dd>Enable the zoneinfo collector (default: disabled).</dd> 
<dt><b>--web.telemetry-path</b></dt> 
<dd>Path under which to expose metrics.</dd> 
<dt><b>--web.disable-exporter-metrics</b></dt> 
<dd>Exclude metrics about the exporter itself (promhttp_*, process_*, go_*).</dd> 
<dt><b>--web.max-requests=40</b></dt> 
<dd>Maximum number of parallel scrape requests. Use 0 to disable.</dd> 
<dt><b>--collector.disable-defaults</b></dt> 
<dd>Set all collectors to disabled by default.</dd> 
<dt><b>--runtime.gomaxprocs=1</b></dt> 
<dd>The target number of CPUs Go will run on (GOMAXPROCS)</dd> 
<dt><b>--web.systemd-socket</b></dt> 
<dd>Use systemd socket activation listeners instead of port listeners (Linux only).</dd> 
<dt><b>--web.listen-address=:9100</b></dt> 
<dd>Addresses on which to expose metrics and web interface. Repeatable for multiple addresses. Examples: `:9100` or `[::1]:9100` for http, `vsock://:9100` for vsock</dd> 
<dt><b>--web.config.file</b></dt> 
<dd>Path to configuration file that can enable TLS or authentication. See: https://github.com/prometheus/exporter-toolkit/blob/master/docs/web-configuration.md</dd> 
<dt><b>--log.level=info</b></dt> 
<dd>Only log messages with the given severity or above. One of: [debug, info, warn, error]</dd> 
<dt><b>--log.format=logfmt</b></dt> 
<dd>Output format of log messages. One of: [logfmt, json]</dd> 
<dt><b>--version</b></dt> 
<dd>Show application version.</dd>
</dl>
