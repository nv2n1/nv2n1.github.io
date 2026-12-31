---
title: "ledmon(8)"
name: "ledmon"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ledmon/"
description: "ledmon – Intel(R) LED monitor service for storage enclosures."
---

<p>ledmon – Intel(R) LED monitor service for storage enclosures.</p> <h2>SYNOPSIS</h2>
<pre><code>ledmon [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The ledmon application is a daemon process used to monitor a state of software RAID devices (md only) or a state of block devices. The state is visualizing on LEDs associated to each slot in an enclosure or a drive bay. There are two types of system: 2-LEDs system (Activity LED, Status LED) and 3-LEDs system (Activity LED, Locate LED, Fail LED). This application has the highest priority when accessing the LEDs.</p>
<p>The ledmon application supports LED management of the SAS/SATA and PCIe storages.</p>
<p>Supported protocols/methods for LED management are:</p>
<ul> <li><b>SES-2 and SMP</b> for SAS devices,</li> <li><b>LED messages over SGPIO</b> for SATA,</li> <li><b>VMD and NPEM</b> for PCIe.</li>
</ul>
<p><b>SAF-TE</b> protocol is not supported.</p>
<p>For SAS/SATA storages supporting controllers may transmit LED management information to the backplane controllers via the SGPIO interface. The SGPIO bus carries bit patterns, which translate into LED blink patterns in accordance with the International Blinking Pattern Interpretation (IBPI) of SFF-8489 specification for SGPIO. Please note some enclosures do not stick close to the SFF-8489 specification. It might happen that the enclosure processor will accept the IBPI pattern but it will blink LEDs not according to SFF-8489 specification or it has a limited number of patterns supported.</p>
<p>For more information about communication methods please consult the appropriate Specifications.</p>
<p>There's no method provided to specify which RAID volume should be monitored and which not. The ledmon application monitors all RAID devices and visualizes their state.</p>
<p>The ledmon application has been verified to work with Intel(R) storage controllers (i.e. Intel(R) AHCI controller and Intel(R) SAS controller). The application might work with storage controllers of other vendors (especially SAS/SCSI controllers). However storage controllers of other vendors have not been tested.</p>
<p>The ledmon application is part of Intel(R) Enclosure LED Utilities. Only single instance of the application is allowed.</p>
<p>The ledmon utilizes the following documents as references:</p>
<ul> <li>SGPIO (Serial GPIO) - SFF-8485</li> <li>IBPI (International Blinking Pattern Interpretation) - SFF-8489</li> <li>LED Enclosure management messages - AHCI specification rev 1.3, section 12.2.1.</li> <li>SAS (Serial Attached SCSI) - T10/1760-D</li> <li>SES-2 (SCSI Enclosure Services-2) - T10/1559-D</li> <li>SMP (Serial Management Protocol) - T10/1760-D</li> <li>NPEM (Native PCIe Enclosure Management) - PCIe base specification rev 4.0</li> <li>VMD (Intel(R) Volume Management Device) - Intel(R) VROC (VMD NVMe RAID) Quick Configuration Guide rev 1.2</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> or <b>--config</b>=<i>path</i></dt> 
<dd>Sets a path to local configuration file. If this option is specified the global configuration file and user configuration file has no effect.</dd> 
<dt><b>-l</b> or <b>--log</b>=<i>path</i></dt> 
<dd>Sets a path to local log file. If this option is specified the global log file <i>/var/log/ledmon.log</i> is not used.</dd> 
<dt><b>-t</b> or <b>--interval</b>=<i>seconds</i></dt> 
<dd>Sets time interval between scans of sysfs. The value is given in seconds. The minimum is 5 seconds the maximum is not specified.</dd> 
<dt><b>--quiet</b> or <b>--error</b> or <b>--warning</b> or <b>--info</b> or <b>--debug</b> or <b>--all</b></dt> 
<dd>Verbose level - 'quiet' means no logging at all and 'all' means to log everything. The levels are given in order. If user specifies more then one verbose option the last option comes into effect. The default level is 'warning'. Verbose level also can be set by <b>--log-level</b>=<i>level</i>.</dd> 
<dt><b>--foreground</b></dt> 
<dd>Run process foreground instead of a daemon. This option is useful in systemd service file. Another use case of this option is debugging with elevated <b>--log-level</b>=<i>level</i>.</dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Prints this text out and exits.</dd> 
<dt><b>-v</b> or <b>--version</b></dt> 
<dd>Displays version of ledmon and information about the license and exits.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/var/log/ledmon.log</i></dt> 
<dd>Global log file, used by ledmon application. To force logging to user defined file use <i>-l</i> option switch.</dd> 
<dt><i>/etc/ledmon.conf</i></dt> 
<dd>Global configuration file, shared between ledmon and all ledctl application instances. Local configuration file can be used by running ledmon with <i>-c</i> switch.</dd>
</dl> <h2>LICENSE</h2>
<p>Copyright (c) 2009-2022 Intel Corporation.</p>
<p>This program is distributed under the terms of the GNU General Public License as published by the Free Software Foundation. See the build-in help for details on the License and the lack of warranty.</p> <h2>BUGS</h2>
<p>The ledmon application does not recognize PFA state (Predicted Failure Analysis), hence the PFA pattern from SFF-8489 specification is not visualized.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ledctl/">ledctl</a></b>(8), <b>ledmon.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Artur Wojcik &lt;artur.wojcik@intel.com&gt;. It may be used by others.</p>
