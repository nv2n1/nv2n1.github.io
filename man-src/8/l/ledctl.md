---
title: "ledctl(8)"
name: "ledctl"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ledctl/"
description: "ledctl – Intel(R) LED control application for a storage enclosures."
---

<p>ledctl – Intel(R) LED control application for a storage enclosures.</p> <h2>SYNOPSIS</h2>
<pre><code>ledctl [OPTIONS] pattern_name=list_of_devices ...</code></pre><h2>DESCRIPTION</h2>
<p>The ledctl is an user space application designed to control LEDs associated with each slot in an enclosure or a drive bay. The LEDs of devices listed in <i>list_of_devices</i> are set to the given pattern <i>pattern_name</i> and all other LEDs are turned off. User must have root privileges to use this application.</p>
<p>There are two types of systems: 2-LEDs systems (Activity LED, Status LED) and 3-LEDs systems (Activity LED, Locate LED, Fail LED).</p>
<p>The ledctl application supports LED management of the SAS/SATA and PCIe storages.</p>
<p>Supported protocols/methods for LED management are:</p>
<ul> <li><b>SES-2 and SMP</b> for SAS devices,</li> <li><b>LED messages over SGPIO</b> for SATA,</li> <li><b>VMD and NPEM</b> for PCIe.</li>
</ul>
<p><b>SAF-TE</b> protocol is not supported.</p>
<p>For SAS/SATA storages supporting controllers may transmit LED management information to the backplane controllers via the SGPIO interface. The SGPIO bus carries bit patterns, which translate into LED blink patterns in accordance with the International Blinking Pattern Interpretation (IBPI) of SFF-8489 specification for SGPIO. Please note some enclosures do not stick close to the SFF-8489 specification. It might happen that the enclosure processor will accept the IBPI pattern but it will blink LEDs not according to SFF-8489 specification or it has a limited number of patterns supported.</p>
<p>The ledctl application has been verified to work with Intel(R) storage controllers (i.e. Intel(R) AHCI controller and Intel(R) SAS controller). The application might work with storage controllers of other vendors (especially SCSI/SAS controllers). However, storage controllers of other vendors have not been tested.</p>
<p>The ledmon application has the highest priority when accessing LEDs. It means that some patterns set by ledctl may have no effect if ledmon is running (except Locate pattern).</p>
<p>The ledctl application is a part of Intel(R) Enclosure LED Utilities.</p>
<p>The ledctl utilizes the following documents as references:</p>
<ul> <li>SGPIO (Serial GPIO) - SFF-8485</li> <li>IBPI (International Blinking Pattern Interpretation) - SFF-8489</li> <li>LED Enclosure management messages - AHCI specification rev 1.3, section 12.2.1.</li> <li>SAS (Serial Attached SCSI) - T10/1760-D</li> <li>SES-2 (SCSI Enclosure Services-2) - T10/1559-D</li> <li>SMP (Serial Management Protocol) - T10/1760-D</li> <li>NPEM (Native PCIe Enclosure Management) - PCIe base specification rev 4.0</li> <li>VMD (Intel(R) Volume Management Device) - Intel(R) VROC (VMD NVMe RAID) Quick <p>Configuration Guide rev 1.2</p> </li>
</ul> <h3>Pattern Names</h3>
<p>The ledctl application accepts the following names for <i>pattern_name</i> argument according to SFF-8489 specification.</p>
<dl> 
<dt><b>locate</b></dt> 
<dd>Turns Locate LED associated with the given device(s) on.</dd> 
<dt><b>locate_off</b></dt> 
<dd>Turns only Locate LED off.</dd> 
<dt><b>normal</b></dt> 
<dd>Turns Status LED, Failure LED and Locate LED off.</dd> 
<dt><b>off</b></dt> 
<dd>Turns only Status LED and Failure LED off.</dd> 
<dt><b>ica</b> or <b>degraded</b></dt> 
<dd>Visualizes &quot;In a Critical Array&quot; pattern.</dd> 
<dt><b>rebuild</b></dt> 
<dd>Visualizes &quot;Rebuild&quot; pattern.</dd> 
<dt><b>ifa</b> or <b>failed_array</b></dt> 
<dd>Visualizes &quot;In a Failed Array&quot; pattern.</dd> 
<dt><b>hotspare</b></dt> 
<dd>Visualizes &quot;Hotspare&quot; pattern.</dd> 
<dt><b>pfa</b></dt> 
<dd>Visualizes &quot;Predicted Failure Analysis&quot; pattern.</dd> 
<dt><b>failure</b> or <b>disk_failed</b></dt> 
<dd>Visualizes &quot;Failure&quot; pattern.</dd> 
<dt><b>ses_abort</b></dt> 
<dd>SES-2 R/R ABORD</dd> 
<dt><b>ses_rebuild</b></dt> 
<dd>SES-2 REBUILD/REMAP</dd> 
<dt><b>ses_ifa</b></dt> 
<dd>SES-2 IN FAILED ARRAY</dd> 
<dt><b>ses_ica</b></dt> 
<dd>SES-2 IN CRIT ARRAY</dd> 
<dt><b>ses_cons_check</b></dt> 
<dd>SES-2 CONS CHECK</dd> 
<dt><b>ses_hotspare</b></dt> 
<dd>SES-2 HOT SPARE</dd> 
<dt><b>ses_rsvd_dev</b></dt> 
<dd>SES-2 RSVD DEVICE</dd> 
<dt><b>ses_ok</b></dt> 
<dd>SES-2 OK</dd> 
<dt><b>ses_ident</b></dt> 
<dd>SES-2 IDENT</dd> 
<dt><b>ses_rm</b></dt> 
<dd>SES-2 REMOVE</dd> 
<dt><b>ses_insert</b></dt> 
<dd>SES-2 INSERT</dd> 
<dt><b>ses_missing</b></dt> 
<dd>SES-2 MISSING</dd> 
<dt><b>ses_dnr</b></dt> 
<dd>SES-2 DO NOT REMOVE</dd> 
<dt><b>ses_active</b></dt> 
<dd>SES-2 ACTIVE</dd> 
<dt><b>ses_enable_bb</b></dt> 
<dd>SES-2 ENABLE BYP B</dd> 
<dt><b>ses_enable_ba</b></dt> 
<dd>SES-2 ENABLE BYP A</dd> 
<dt><b>ses_devoff</b></dt> 
<dd>SES-2 DEVICE OFF</dd> 
<dt><b>ses_fault</b></dt> 
<dd>SES-2 FAULT</dd> 
<dt><b>ses_prdfail</b></dt> 
<dd>SES-2 PRDFAIL</dd>
</dl> <h3>Patterns Translation</h3>
<p>When non SES-2 pattern is send to device in enclosure automatic translation is being done.</p>
<dl> 
<dt><b>locate</b></dt> 
<dd><i>locate</i> is translated to <i>ses_ident</i></dd> 
<dt><b>locate_off</b></dt> 
<dd><i>locate_off</i> is translated to <i>~ses_ident</i></dd> 
<dt><b>normal</b> or <b>off</b></dt> 
<dd><i>normal</i> or <i>off</i> is translated to <i>ses_ok</i></dd> 
<dt><b>ica</b> or <b>degraded</b></dt> 
<dd><i>ica</i> or <i>degraded</i> is translated to <i>ses_ica</i></dd> 
<dt><b>rebuild</b></dt> 
<dd><i>rebuild</i> is translated to <i>ses_rebuild</i></dd> 
<dt><b>ifa</b> or <b>failed_array</b></dt> 
<dd><i>ifa</i> or <i>failed_array</i> is translated to <i>ses_ifa</i></dd> 
<dt><b>hotspare</b></dt> 
<dd><i>hotspare</i> is translated to <i>ses_hotspare</i></dd> 
<dt><b>pfa</b></dt> 
<dd><i>pfa</i> is translated to <i>ses_prdfail</i></dd> 
<dt><b>failure</b> or <b>disk_failed</b></dt> 
<dd><i>failure</i> or <i>disk_failed</i> is translated to <i>ses_fault</i></dd>
</dl> <h3>List of Devices</h3>
<p>The application accepts a list of devices in two formats. The first format is a list with comma separated elements. The second format is a list in curly braces and elements are separated by space. See examples section below for details.</p>
<p>A device is a path to file in /dev directory or in /sys/block directory.</p>
<p>The LEDs of devices listed in <i>list_of_devices</i> are set to the given pattern <i>pattern_name</i> and all other LEDs, on all devices, are turned off (unless --listed-only option is given).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b> or <b>--log</b>=<i>path</i></dt> 
<dd>Sets a path to local log file. If this option is specified the global log file <i>/var/log/ledctl.log</i> is not used.</dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Prints this text out and exits.</dd> 
<dt><b>-v</b> or <b>--version</b></dt> 
<dd>Displays version of ledctl and information about the license and exits.</dd> 
<dt><b>-L</b> or <b>--list-controllers</b></dt> 
<dd>Prints information (system path and type) of all controllers detected by ledmon and exits.</dd> 
<dt><b>-P</b> or <b>--list-slots</b> <b>--controller-type</b>=<i>controller-type</i></dt> 
<dd>Prints all slots for the controller type. Slot definition depends on the controller and is unique across all controllers of the same type. <p>Definitions for supported controller types are described below:</p> </dd>
</dl> <ul> <li>VMD - PCI Express Hot Plug Controller Driver slot number</li> <li>NPEM - PCI Express Downstream Port address</li>
</ul> <p>Command returns a list of all slots for the controller type with current state and attached device name (if any). <i>controller-type</i> is type of controller (vmd, NPEM) that should be scanned here.</p> <dl> 
<dt><b>-G</b> or <b>--get-slot</b> <b>--controller-type</b>=<i>controller-type</i> <b>--device</b>=<i>device</i></dt> 
<dd>Displays slot details of given device. <i>device</i> is devnode of selected drive.</dd> 
<dt><b>-G</b> or <b>--get-slot</b> <b>--controller-type</b>=<i>controlle-typer</i> <b>--slot</b>=<i>slot</i></dt> 
<dd>Displays details of given slot. <i>slot</i> is unique slot identifier.</dd> 
<dt><b>-S</b> or <b>--set-slot</b> <b>--controller-type</b>=<i>controller-type</i> <b>--slot</b>=<i>slot</i> <b>--state</b>=<i>IBPI_state</i></dt> 
<dd>Changes led state for given slot. <i>controller-type</i> is type of the controller. <i>slot</i> is unique slot identifier. <i>IBPI_state</i> is led pattern.</dd> 
<dt><b>-x</b> or <b>--listed-only</b></dt> 
<dd>With this option ledctl will change state only on devices listed in CLI. The rest of devices will not be touched.</dd> 
<dt><b>--quiet</b> or <b>--error</b> or <b>--warning</b> or <b>--info</b> or <b>--debug</b> or <b>--all</b></dt> 
<dd>Verbose level - 'quiet' means no logging at all and 'all' means to log everything. The levels are given in order. If user specifies more then one verbose option the last option comes into effect. The default level is 'warning'. Verbose level also can be set by <b>--log-level</b>=<i>level</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/var/log/ledctl.log</i></dt> 
<dd>Global log file, used by all instances of ledctl application. To force logging to user defined file use <i>-l</i> option switch.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example illustrates how to set <i>locate</i> on a single block device. Note that all remaining LEDs, on all devices, will be turned off.</p>

<pre>    ledctl locate=/dev/sda
</pre>
<p>The following example illustrates how to set <i>locate_off</i> on a single block device.</p>

<pre>    ledctl --listed-only locate_off=/dev/sda
</pre>
<p>The following example illustrates how to set <i>off</i> on the given devices. It uses second format of device list.</p>

<pre>     ledctl --listed-only off={ /dev/sda /dev/sdb }
</pre>
<p>The following example illustrates how to set <i>locate</i> and <i>rebuild</i> on different devices at the same time. It uses the second format of device list.</p>

<pre>     ledctl --listed-only locate={ /dev/sdb } rebuild={ /sys/block/sdc }
</pre>
<p>The following example illustrates how to <i>locate</i> on three block devices. It uses the first format of device list.</p>

<pre>     ledctl --listed-only locate=/dev/sda,/dev/sdb,/dev/sdc
</pre>
<p>The following example illustrates how to set <i>locate</i> and <i>rebuild</i> on different devices at the same time. It uses the first format of device list.</p>

<pre>     ledctl --listed-only locate=/dev/sdb rebuild=/sys/block/sdc
</pre>
<p>The following example illustrates how to set <i>locate</i> and <i>rebuild</i> on different devices at the same time. It uses the both formats of device list.</p>

<pre>     ledctl --listed-only locate={ /dev/sdb } rebuild=/sys/block/sdc
</pre> <h2>LICENSE</h2>
<p>Copyright (c) 2009-2022 Intel Corporation.</p>
<p>This program is distributed under the terms of the GNU General Public License as published by the Free Software Foundation. See the built-in help for details on the License and the lack of warranty.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ledmon/">ledmon</a></b>(8), <b>ledmon.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Artur Wojcik &lt;artur.wojcik@intel.com&gt;. It may be used by others.</p>
