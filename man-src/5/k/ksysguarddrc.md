---
title: "ksysguarddrc(5)"
name: "ksysguarddrc"
section: "5"
letter: "k"
url: "/docs/linux/man/5-ksysguarddrc/"
description: "ksysguarddrc - ksysguardd configuration"
---

ksysguarddrc - ksysguardd configuration

<h2>Description</h2>

ksysguardd uses a configuration file at /etc/ksysguarddrc.

<h2>Parameters</h2>

There are 2 sections of configuration in the ksysguardd configuration file: LogFiles, Sensors.

<h2>[LogFiles] OPTIONS</h2>

the list of all available logfiles messages:/var/log/messages,kern:/var/log/kern.log,daemon:/var/log/daemon.log,syslog:/var/log/syslog,auth:/var/log/auth.log

<h2>[Sensors] OPTIONS</h2>

Sensors: the list of all accessible sensors 
Apm&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Advanced Power Management 
Acpi&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Advanced Configuration and Power Interface 
CpuInfo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;CPU-Clock information 
DiskStat&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;partition space. Data comes from mtab, getmntent()&nbsp;and statfs() 
DiskStats&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;disk throughput. Data comes from&nbsp;/etc/diskstats 
LmSensors&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;information about motherboard and CPU 
LoadAvg&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;system load values 
LogFile&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;local logfiles 
Memory&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;physical memory and swap 
NetDev&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;throughput of network interfaces 
NetStat&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;number of TCP/UDP/ICMP/Unix sockets 
ProcessList&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;current processes 
SoftRaid&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Monitors software raid devices. See mdadm. 
Stat&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;interrupts, CPU and disk throughput. Data comes from&nbsp;/etc/stat 
Uptime&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;System uptime. Data comes from&nbsp;/etc/uptime Sensors=ProcessList,Memory,Stat,NetDev,NetStat,Apm,Acpi,CpuInfo,LoadAvg,LmSensors,DiskStat,LogFile,DiskStats,Uptime,SoftRaid

<h2>Files</h2>

/etc/ksysguarddrc
