---
title: "freeipmi(7)"
name: "freeipmi"
section: "7"
letter: "f"
url: "/docs/linux/man/7-freeipmi/"
description: "freeipmi – FreeIPMI overview"
---

<p>FreeIPMI – FreeIPMI overview</p> <h2>Introduction</h2>
<p>FreeIPMI provides in-band and out-of-band IPMI software based on the IPMI v1.5/2.0 specification.</p> <h2>What is IPMI?</h2>
<p>The IPMI specification defines a set of interfaces for platform management and is implemented by a number vendors for system management. The features of IPMI that most users will be interested in are sensor monitoring, system event monitoring, power control, and serial-over-LAN (SOL). The FreeIPMI tools and libraries listed below should provide users with the ability to access and utilize these and many other features of IPMI.</p> <h2>Getting Started with IPMI</h2>
<p>IPMI can be used in-band (i.e. running on a machine locally) or out-of-band (i.e. connecting remotely).</p>
<p>Most FreeIPMI tools can operate in-band by using one of the in-band drivers included. These in-band drivers include a userspace KCS interface driver, a SSIF driver through the Linux SSIF device (i.e. /dev/i2c-0), the OpenIPMI Linux kernel driver (i.e. /dev/ipmi0), the Sun/Solaris BMC driver (i.e. /dev/bmc), and the Intel DCMI/MEI driver (i.e. /dev/dcmi). If your system requires the use of installed drivers, those appropriate modules must be installed ahead of time. However, most systems should automatically load these drivers when appropriate.</p>
<p>Under most scenarios, the FreeIPMI tools should automatically discover which in-band interface to use and the proper settings to use. Users may execute the tools on the command line to begin using them. Some motherboards may require you to determine driver type, addresses, paths, etc. on your own and pass them as command line options to the tools. You may use <b><a href="/docs/linux/man/8-ipmi-locate/">ipmi-locate</a>(8)</b> to help determine this information. Other tools such as <b><a href="/docs/linux/man/8-dmidecode/">dmidecode</a>(8)</b> may also provide this information.</p>
<p>To use IPMI out-of-band with tools such as <b><a href="/docs/linux/man/8-ipmipower/">ipmipower</a>(8)</b> or <b><a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8),</b> the remote machine's BMC must first be configured for out of band communication. Typically, this involves setting a username, password, IP address, MAC address, and a few other parameters. This can be done using the tool <b>ipmi-config(8).</b> Additional information on how to configure with <b>ipmi-config(8)</b> can be found in the <b>ipmi-config.conf(5)</b> manpage. Some vendors may pre-configure their motherboards with default values so that <b>ipmi-config(8)</b> can be used remotely to configure the machine. However, most of the time, the BMC must be configured in-band before out-of-band access can be allowed (for example, the correct IP address and MAC address must be configured).</p>
<p>In order to remotely connect to a machine, you typically must specify the host, username, and password for the tool in order to connect. Depending on configuration settings, a K_g key, privilege level, authentication type, cipher suite id, or protocol version may need to be specified.</p>
<p>Some vendors may have not implemented IPMI properly and a workaround must be specified into FreeIPMI to ensure the tool can execute properly. For example, a fair number of vendors have populated their FRU records with invalid checksums. To properly ignore these set of checksums a <i>skipchecks</i> workaround has been added to <b><a href="/docs/linux/man/8-ipmi-fru/">ipmi-fru</a>(8).</b> Please see each of the tool manpages to see a list of available workarounds.</p>
<p>Additional information, examples, and general trouble-shooting can be found in each of the tool manpages.</p> <h2>General Use</h2>
<p>The primary tools that most users of FreeIPMI will be interested in for system management are the following:</p>
<p><b>ipmi-sensors</b></p>
<p>A tool to read IPMI sensor readings to aid in system monitoring.</p>
<p><b>ipmi-sel</b></p>
<p>A tool to read and manage IPMI System Event Log (SEL) records to aid in system debugging.</p>
<p><b>ipmipower</b></p>
<p>A tool for remote power control.</p>
<p><b>ipmiconsole</b></p>
<p>A tool for Serial-over-Lan (SOL) console access.</p>
<p>Many other tools and libraries are listed below that cover additional features and areas of IPMI.</p>
<p>Additional information, examples, and general trouble-shooting can be found in each of the tool manpages.</p> <h2>Configuration</h2>
<p>In order to avoid typing in a long list of command line options to specify IPMI communication requirements every time a command is executed (e.g. driver paths, usernames, passwords, etc.), an alternate set of default values can be set for most FreeIPMI tools in the FreeIPMI configuration file. See <b><a href="/docs/linux/man/5-freeipmi-conf/">freeipmi.conf</a>(5)</b> for more information.</p> <h2>HPC Support</h2>
<p>Much of FreeIPMI was written with HPC support in mind. <b>Ipmi-config(8)</b> comes with file input/output support so that configuration can be copied and verified across nodes in a cluster. Most tools (like <b><a href="/docs/linux/man/8-ipmipower/">ipmipower</a>(8)</b> and <b><a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8)</b> ) come with hostrange support so multiple hosts can be specified on the command line at the same time and IPMI can be executed against the hosts in parallel. See tool manpages for more information. Also see the document <i>freeipmi-hostrange.txt</i> for detailed usage and explanation. <b><a href="/docs/linux/man/8-ipmi-sensors/">Ipmi-sensors</a>(8)</b> and the <b><a href="/docs/linux/man/3-libipmimonitoring/">libipmimonitoring</a>(3)</b> library support the ability to interpret sensor readings as well as just reporting them. By mapping sensor readings into NOMINAL, WARNING, or CRITICAL states, it makes monitoring sensors easier across large numbers of nodes.</p> <h2>Development</h2>
<p>For information on the libraries that can be used to program IPMI applications with, please see <b><a href="/docs/linux/man/3-libfreeipmi/">libfreeipmi</a>(3),</b> <b><a href="/docs/linux/man/3-libipmiconsole/">libipmiconsole</a>(3),</b> <b><a href="/docs/linux/man/3-libipmimonitoring/">libipmimonitoring</a>(3),</b> <b>and <a href="/docs/linux/man/3-libipmidetect/">libipmidetect</a>(3).</b> Or see the document <i>freeipmi-libraries.txt</i>.</p> <h2>Project Tools</h2>
<p>The following tools are distributed and supported by FreeIPMI.</p>
<p><b>bmc-info</b></p>
<p>A tool to read information about a BMC such as device version numbers, device support, and globally unique IDs (guids).</p>
<p><b>bmc-watchdog</b></p>
<p>A tool/daemon to manage a BMC Watchdog. This tool is typically used for system timeout management and automatic system restarts in the event of a system crash.</p>
<p><b>ipmi-chassis</b></p>
<p>A tool to manage/monitor a chassis, such as chassis power, identification (i.e. LED control), and status.</p>
<p><b>ipmi-fru</b></p>
<p>A tool to read field replaceable unit (FRU) information from a motherboard/machine.</p>
<p><b>ipmi-sel</b></p>
<p>A tool to read and manage IPMI System Event Log (SEL) records. SEL records store system event information and may be useful for debugging problems.</p>
<p><b>ipmi-sensors</b></p>
<p>A tool to read IPMI sensor readings and sensor data repository (SDR) information.</p>
<p><b>ipmipower</b></p>
<p>A tool for remote power control.</p>
<p><b>ipmiconsole</b></p>
<p>A tool for Serial-over-Lan (SOL) console access.</p>
<p><b>ipmi-config</b></p>
<p>A tool to configure BMC and IPMI information. In can be used to configured usernames, passwords, networking information, security, Serial-over-LAN (SOL), Platform Event Filtering (PEF), boot devices, power restoration policy, sensor thresholds, sensor events, and many more configuration options.</p>
<p><b>ipmi-raw</b></p>
<p>A tool that provides hex input/output of IPMI commands.</p>
<p><b>ipmi-locate</b></p>
<p>A tool that can probe for information about the location of a BMC device, such as device addresses.</p>
<p><b>ipmi-pet</b></p>
<p>A tool to parse and interpret Platform Event Traps (PET).</p>
<p><b>ipmi-dcmi</b></p>
<p>A tool to perform Data Center Manageability Interface (DCMI) IPMI extension commands. Supports extensions for asset management and power usage management.</p>
<p><b>bmc-device</b></p>
<p>A tool to perform advanced BMC commands, such as resetting the BMC, configuring ACPI, configuring SDR/SEL time, manually generating events, re-arming sensors, and configuring manufacturer settings.</p>
<p><b>ipmiping</b></p>
<p>An IPMI ping tool for debugging.</p>
<p><b>rmcpping</b></p>
<p>A RMCP ping tool for debugging.</p>
<p><b>ipmi-oem</b></p>
<p>An IPMI tool for OEM specific commands.</p>
<p><b>ipmidetect/ipmidetectd</b></p>
<p>A tool and daemon for IPMI node detection.</p>
<p><b>ipmiseld</b></p>
<p>A daemon that regularly polls the SEL and stores the events to the local syslog.</p>
<p>Additional information, examples, and general trouble-shooting can be found in each of the tool manpages.</p> <h2>Project Libraries</h2>
<p>The following libraries are distributed and supported by FreeIPMI.</p>
<p><b>libfreeipmi</b></p>
<p>A C library that includes KCS, SSIF, and OpenIPMI Linux, and Solaris BMC drivers, IPMI 1.5 and IPMI 2.0 LAN communication interfaces, IPMI packet building utilities, IPMI command utilities, and utilities for reading/interpreting/managing IPMI. This library is for programmers intimately familiar with the IPMI protocol and IPMI specification. Most users may wish to use the libraries listed below.</p>
<p><b>libipmiconsole</b></p>
<p>A library for Serial-over-Lan (SOL) console access. SOL console access is abstracted into a file descriptor interface, so users may read and write console data through a file descriptor.</p>
<p><b>libipmimonitoring</b></p>
<p>A library for sensor and system event log (SEL) monitoring that abstracts away most IPMI details. Interpretation of those sensors and events is abstracted into an API with an iterator interface.</p>
<p><b>libipmidetect</b></p>
<p>A library for IPMI node detection.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2015 FreeIPMI Core Team.</p>
<p>FreeIPMI is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libfreeipmi/">libfreeipmi</a>(3), <a href="/docs/linux/man/3-libipmiconsole/">libipmiconsole</a>(3), <a href="/docs/linux/man/3-libipmidetect/">libipmidetect</a>(3), <a href="/docs/linux/man/3-libipmimonitoring/">libipmimonitoring</a>(3), <a href="/docs/linux/man/5-freeipmi-conf/">freeipmi.conf</a>(5), <a href="/docs/linux/man/8-bmc-device/">bmc-device</a>(8), <a href="/docs/linux/man/8-bmc-info/">bmc-info</a>(8), <a href="/docs/linux/man/8-bmc-watchdog/">bmc-watchdog</a>(8), <a href="/docs/linux/man/8-ipmi-chassis/">ipmi-chassis</a>(8), ipmi-config(8), <a href="/docs/linux/man/8-ipmi-fru/">ipmi-fru</a>(8), <a href="/docs/linux/man/8-ipmi-locate/">ipmi-locate</a>(8), <a href="/docs/linux/man/8-ipmi-oem/">ipmi-oem</a>(8), <a href="/docs/linux/man/8-ipmi-pet/">ipmi-pet</a>(8), <a href="/docs/linux/man/8-ipmi-raw/">ipmi-raw</a>(8), <a href="/docs/linux/man/8-ipmi-sel/">ipmi-sel</a>(8), <a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8), <a href="/docs/linux/man/8-ipmiconsole/">ipmiconsole</a>(8), <a href="/docs/linux/man/8-ipmidetect/">ipmidetect</a>(8), <a href="/docs/linux/man/8-ipmiping/">ipmiping</a>(8), <a href="/docs/linux/man/8-ipmipower/">ipmipower</a>(8), <a href="/docs/linux/man/8-rmcpping/">rmcpping</a>(8)</p>
<p>http://www.gnu.org/software/freeipmi/</p>
