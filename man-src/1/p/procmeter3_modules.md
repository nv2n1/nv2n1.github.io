---
title: "procmeter3_modules(1)"
name: "procmeter3_modules"
section: "1"
letter: "p"
url: "/docs/linux/man/1-procmeter3_modules/"
description: "procmeter3_modules – The modules that are used by the procmeter3, procmeter3-xaw, gprocmeter3, procmeter3-gtk1, procmeter3-gtk2, procmeter3-gtk3, procmeter3-log and procmeter3-lcd programs."
---

<p>procmeter3_modules – The modules that are used by the procmeter3, procmeter3-xaw, gprocmeter3, procmeter3-gtk1, procmeter3-gtk2, procmeter3-gtk3, procmeter3-log and procmeter3-lcd programs.</p>
 <h2>DESCRIPTION</h2>
<p>The ProcMeter3 programs provide a framework that allows displaying of information in various formats. The collection of the data to be displayed is performed by a set of loadable modules.</p>
 <h2>MODULES</h2>
<p>The modules that are provided with the program are the following:</p>
<dl> 
<dt><b>ACPI</b></dt> 
<dd>Advanced Configuration and Power Interface information. These outputs are only available if you have enabled ACPI in the Linux kernel and you have the appropriate hardware. ACPI can report various information about a system's battery, and may also have thermal outputs available.</dd> 
<dt><b>APM</b></dt> 
<dd>Advanced Power Management information. These outputs are only available if you have configured the Linux kernel to have the APM feature and you have the appropriate hardware. The outputs can tell you the amount of time remaining and the state of charge of the battery.</dd> 
<dt><b>Battery</b></dt> 
<dd>Battery information from /sys/class/power_supply/ which is the new replacement for battery information from ACPI or APM and contains more information about the battery.</dd> 
<dt><b>Biff</b></dt> 
<dd>Monitors the e-mail inbox (in <b>/var/spool/mail/&lt;username&gt;</b> or <b>/var/mail/&lt;username&gt;</b> ) and indicates the number of e-mails that are waiting and the size of the inbox. The <i>options</i> parameter in the <b>.procmeterrc</b> file can be used to specify an alternate filename to use for the inbox.</dd> 
<dt><b>CPUInfo</b></dt> 
<dd>Information about the CPUs in the system, currently only the CPU speed in MHz.</dd> 
<dt><b>Date_Time</b></dt> 
<dd>The current date and time and the amount of time since the system was last booted. Different outputs are available that allow the format of the date and time information to be changed. For the time outputs the <i>options</i> parameter in the <b>.procmeterrc</b> file can be set to 12 to indicate that a 12 hour format with AM/PM is to be used.</dd> 
<dt><b>DiskUsage</b></dt> 
<dd>Shows the percentage of the disk that is used and the amount of free space for each of the local disks that it finds are mounted or can be mounted when the program starts. Extra disks can be passed as options using the <i>options</i> parameter in the <b>.procmeterrc</b> file to contain a space separated list of mount points.</dd> 
<dt><b>FanSpeed</b></dt> 
<dd>Information from hardware sensors for fan speed (requires libsensors library installed but does read sensors.conf file for system customisation). The <i>options</i> parameter in the <b>.procmeterrc</b> file can be used to specify an alternate sensors configuration filename to use instead of the default. If this is used then it must be used in each of the FanSpeed, Temperature and Voltage modules.</dd> 
<dt><b>LogFile</b></dt> 
<dd>Monitors the size and number of lines and the rate of increase of the size or number of lines in a set of log files. The <i>options</i> parameter in the <b>.procmeterrc</b> file contains a space separated list of log file names.</dd> 
<dt><b>Longrun</b></dt> 
<dd>For systems with the Transmeta Crueso processor, information about longrun. Will not work unless the kernel is compiled with CPUID support, and /dev/cpu/0/cpuid must be readable by ProcMeter. (Allow regular users to access the cpuid device at your own risk!)</dd> 
<dt><b>Memory</b></dt> 
<dd>The amount of memory that is used for programs, buffers, cache and the amount that is free. This is the same information that is available from the <b>free</b> program, but is available here as a graph, bar or as text.</dd> 
<dt><b>Network</b></dt> 
<dd>The network devices and the amount of traffic on each of them. It will automatically pick up available devices when it starts. To specify others use the <i>options</i> parameter in the <b>.procmeterrc</b> configuration file which is a space separated list of device names.</dd> 
<dt><b>ProcMeter</b></dt> 
<dd>Information about the procmeter program itself.</dd> 
<dt><b>Processes</b></dt> 
<dd>The load average and the number of processes running and starting.</dd> 
<dt><b>Sensors</b></dt> 
<dd>Information from hardware sensors for temperature and fan speed (simple version with fixed scaling).</dd> 
<dt><b>Stat-CPU</b></dt> 
<dd>More detailed statistics about individual CPU usage including individual CPU usage for SMP machines.</dd> 
<dt><b>Stat-Disk</b></dt> 
<dd>More detailed statistics about individual disk usage read and write. For older Linux kernels (before version 2.4) there is only support for up to 4 disks (this limit is set by the kernel and not by ProcMeter). For version 2.4 or later kernels the limit is removed and the disk names are picked up when the program starts. For version 2.6 or later kernels individual partitions are available. To force other disks to be listed use the <i>options</i> parameter in the <b>.procmeterrc</b> configuration file which is a space separated list of device names (e.g. /dev/fd0).</dd> 
<dt><b>Stat-Intr</b></dt> 
<dd>More detailed statistics about individual interrupts including support for up to 256 interrupts. If fewer interrupts are wanted then the <i>options</i> parameter in the <b>.procmeterrc</b> configuration file can be set to the maximum number to display.</dd> 
<dt><b>Statistics</b></dt> 
<dd>Low level system statistics. For example CPU usage, context switches, interrupts, disk usage (before kernel 2.6), swapping and paging (before kernel 2.6).</dd> 
<dt><b>Temperature</b></dt> 
<dd>Information from hardware sensors for temperature (requires libsensors library installed but does read sensors.conf file for system customisation). The <i>options</i> parameter in the <b>.procmeterrc</b> file can be used to specify an alternate sensors configuration filename to use instead of the default. If this is used then it must be used in each of the FanSpeed, Temperature and Voltage modules.</dd> 
<dt><b>Uname</b></dt> 
<dd>The system information, hostname and Linux kernel version, the same as the output of the <b>uname</b> program.</dd> 
<dt><b>VM_Statistics</b></dt> 
<dd>Low level system statistics about virtual memory (swapping and paging) for kernel version 2.6 where the information has moved from the Statistics section.</dd> 
<dt><b>Voltage</b></dt> 
<dd>Information from hardware sensors for voltages (requires libsensors library installed but does read sensors.conf file for system customisation). The <i>options</i> parameter in the <b>.procmeterrc</b> file can be used to specify an alternate sensors configuration filename to use instead of the default. If this is used then it must be used in each of the FanSpeed, Temperature and Voltage modules.</dd> 
<dt><b>Wireless</b></dt> 
<dd>Information about wireless network devices. It will automatically pick up available devices when it starts. To specify others use the <i>options</i> parameter in the <b>.procmeterrc</b> configuration file which is a space separated list of device names.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>procmeter3(1), procmeter3-xaw(1), gprocmeter3(1), procmeter3-gtk1(1), procmeter3-gtk2(1), procmeter3-gtk3(1), procmeter3-log(1), procmeter3-lcd(1), procmeterrc(5).</p>
<p>biff(1) <a href="/docs/linux/man/1-free/">free</a>(1) <a href="/docs/linux/man/1-uname/">uname</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Andrew M. Bishop (c) 2007-2012</p>
