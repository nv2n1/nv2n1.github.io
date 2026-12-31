---
title: "ocf_pacemaker_sysinfo(7)"
name: "ocf_pacemaker_sysinfo"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_sysinfo/"
description: "ocf_pacemaker_SysInfo – SysInfo resource agent"
---

<p>ocf_pacemaker_SysInfo – SysInfo resource agent</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_pidfile=string] [OCF_RESKEY_delay=string] [OCF_RESKEY_disks=string] [OCF_RESKEY_disk_unit=select] [OCF_RESKEY_min_disk_free=string]</p><p>SysInfo [start | stop | monitor | reload-agent | meta-data | validate-all]</p><h2>DESCRIPTION</h2>
<p>This is a SysInfo Resource Agent. It records (in the CIB) various attributes of a node Sample Linux output: arch: i686 os: Linux-2.4.26-gentoo-r14 free_swap: 1999 cpu_info: Intel(R) Celeron(R) CPU 2.40GHz cpu_speed: 4771.02 cpu_cores: 1 cpu_load: 0.00 ram_total: 513 ram_free: 117 root_free: 2.4 #health_disk: red Sample Darwin output: arch: i386 os: Darwin-8.6.2 cpu_info: Intel Core Duo cpu_speed: 2.16 cpu_cores: 2 cpu_load: 0.18 ram_total: 2016 ram_free: 787 root_free: 13 #health_disk: green Units: free_swap: MB ram_*: MB cpu_speed (Linux): bogomips cpu_speed (Darwin): GHz *_free: GB (or user-defined: disk_unit)</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_pidfile</b> = string [/SysInfo-]</p>
<p>PID file</p>
<p><b>OCF_RESKEY_delay</b> = string [0s]</p>
<p>Dampening Delay</p><p>Interval to allow values to stabilize</p> <p><b>OCF_RESKEY_disks</b> = string</p>
<p>List of Filesytems/Paths to query for free disk space</p><p>Filesystems or Paths to be queried for free disk space as a SPACE separated list - e.g &quot;/dev/sda1 /tmp&quot;. Results will be written to an attribute with leading slashes removed, and other slashes replaced with underscore, and the word 'free' appended - e.g for /dev/sda1 it would be 'dev_sda1_free'. Note: The root filesystem '/' is always queried to an attribute named 'root_free'</p> <p><b>OCF_RESKEY_disk_unit</b> = select [G]</p>
<p>Unit to report disk free space in</p><p>Unit to report disk free space in. Can be one of: B, K, M, G, T, P (case-insensitive)</p> <p><b>OCF_RESKEY_min_disk_free</b> = string []</p>
<p>minimum disk free space required</p><p>The amount of free space required in monitored disks. If any of the monitored disks has less than this amount of free space, , with the node attribute &quot;#health_disk&quot; changing to &quot;red&quot;, all resources will move away from the node. Set the node-health-strategy property appropriately for this to take effect. If the unit is not specified, it defaults to disk_unit.</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
