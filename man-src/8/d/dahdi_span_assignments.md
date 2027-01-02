---
title: "dahdi_span_assignments(8)"
name: "dahdi_span_assignments"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dahdi_span_assignments/"
description: "dahdi_span_assignments – handle DAHDI spans assignments"
---

<p>dahdi_span_assignments – handle DAHDI spans assignments</p> <h2>SYNOPSIS</h2>
<p>dahdi_span_assignments [-v|--verbose] [-n|--dry-run] &lt;add|remove|auto&gt; [devpath...]</p><p>dahdi_span_assignments [-v|--verbose] list [devpath...]</p><p>dahdi_span_assignments [-v|--verbose] [-k|--key key] dumpconfig</p><p>dahdi_span_assignments -h|--help</p><h2>DESCRIPTION</h2>
<p>Channels in DAHDI devices (such as DAHDI PCI cards) are groups to logical units called &quot;spans&quot; (for example: a port in a digital card is a span). When the kernel module parameter <b>dahdi.auto_assign_span</b> is unset, DAHDI devices that register with DAHDI don't cause their spans to be automatically assigned.</p>
<p>This allows user-space to order DAHDI to assign them to specific span and channel numbers. That way, specific spans on specific DAHDI devices may be assigned with specific span and channel numbers <b>regardless</b> of the registration order of the hardware (or if all hardware is present at all).</p>
<p><b>dahdi_span_assignments</b> is used to assign those spans or to help creating the configuration file used in their assignment: <b>/etc/dahdi/assigned-spans.conf .</b></p>
 <h2>SUB-COMMANDS</h2>
<p>There are several sub-commands.</p>
<p>All sub-commands take an optional list of paths to SysFS nodes of devices. If given, the command will only operate on those DAHDI devices. The default is to operate on all devices (which would normally be the sane case when running from the command-line).</p>
<p><b>add <b>[</b><i>devpath </i><b>...]</b></b></p>
<p>Applies to all devices or to those listed on the command line. Parameters are paths (in SysFS) to DAHDI devices with unassigned spans.</p><p>The command will assign spans with DAHDI according to configuration in <b>assigned-spans.conf</b>.</p>
<p>If no line matches the span, or if the assignment for it fails (it is not available) it will remain unassigned.</p>
<p>If any of the span settings fails (the span number or range of channels is already in use), the program will print a message, but continue applying the others. In such a case you should fix assigned-spans.conf and re-run <b>add</b> (or run <b>auto</b> to give those channels the first available range and regenerate the file with 'dahdi_genconf assignedspans').</p> <p><b>remove <b>[</b><i>devpath </i><b>...]</b></b></p>
<p>Applies to all devices or to those listed on the command line. Parameters are paths (in SysFS) to DAHDI devices with assigned spans.</p><p>The command will un-assign them.</p> <p><b>auto <b>[</b><i>devpath </i><b>...]</b></b></p>
<p>Applies to all devices or to those listed on the command line. Parameters are paths (in SysFS) to DAHDI devices with unassigned spans.</p><p>Each span is assigned to first available span number and channel numbers, as if <b>dahdi.auto_assign_span</b> was set. The configuration file doesn't affect these assignments.</p> <p><b>list</b></p>
<p>List all spans in the system.</p>
<p><b>dumpconfig</b></p>
<p>List all assigned spans in the system in a format fit to be used in <b>assigned-spans.conf</b>. Use this to generate a configuration file after you have (automatically or manually) assigned all existing spans.</p><p><b>dahdi_genconf assignedspans</b> uses this command internally.</p>  <h2>OPTIONS</h2>
<p><b>-v --verbose</b></p>
<p>Verbose output.</p>
<p><b>-n --dry-run</b></p>
<p>Don't assign / un-assign spans. Only print commands used to do so.</p>
<p><b>-k <i>key</i></b></p>
<p>For <b>dumpconfig</b> - The key by which to identify the hardware in the generated configuration. Legal values:</p><p><b>hwid</b></p>
<p>Hardware identifier (e.g.: software-readable serial number). This is the default. If the device has no hwid, devpath is used.</p>
<p><b>location</b></p>
<p>The location field (file) in the SysFS device node (directory) for the DAHDI device. If not available (typically: DAHDI version &lt;= 2.7.x), devpath is used.</p>
<p><b>devpath</b></p>
<p>Path in SysFS to the device node.</p>  <h2>CONFIGURATION</h2>
<p><b>/etc/dahdi/assigned-spans.conf</b> is a file with lines specifying assignment of spans.</p>
<p>Empty lines or lines beginning with '#' are ignored.</p>
<p>Each line is in the format of:</p>
<p><i>ID		spanspec ...</i></p>
<p>The <i>ID</i> field specifies the DAHDI device and the <i>spanspecs</i> define how to assign its spans. A line may have multiple <i>spanspecs</i> in a single line (though dumpconfig generates a configuration with one per line).</p>
 <h3>Span Identifier</h3>
<p>A DAHDI device may be specified either by a hardware identifier (a software readable serial number or whatever) or the location in which it is installed on the system. The former makes it simpler to change connector / slot whereas the latter makes it simpler to replace a unit.</p>
<p>The value in this field is matched (when the commands <b>add</b> and <b>remove</b>) are used) to the following values:</p>
<p> <br/> <i>hwid</i> <br/> <b>@</b><i>location</i> <br/> <i>devpath</i></p>
<p>See above for their descriptions. The value may include shell wildcards: *, ? and [], which are used in the match. The values to be matched are first cleaned up: '!' is replaced with '/' and any character beyond &quot;a-zA-Z0-9/:.-&quot; is removed.</p>
 <h3>Span Specification</h3>
<p>Each line should have one or more span specifications: this is the value used to assign a span with DAHDI in the SysFS interface. A specification has three colon-separated numbers:</p>
<p><i>rel_span_no:span_no:first_chan</i></p>
<p>for instance, the following are four span specifications for a quad-E1 device: 1:6:53 2:7:84 3:8:115 4:9:146 occupying spans 6-9 and channels 53-176.</p>
<p><b>rel_span_no</b></p>
<p>The relative number of the span in the device. E.g.: port number.</p>
<p><b>span_no</b></p>
<p>The desired DAHDI span number. Must be available.</p>
<p><b>first_chan</b></p>
<p>The desired DAHDI channel number for the first DAHDI channel in the span. All channels of the span will be assigned following it and hence that space must be available.</p>

 <h2>ENVIRONMENT</h2>
<p><b>DAHDICONFDIR</b></p>
<p>The directory in which assigned-spans.conf resides. /etc/dahdi if not overridden from the environment.</p>
<p><b>DAHDISASSIGNEDSPANSCONF</b></p>
<p>The path to assigned-spans.conf resides. /etc/dahdi/assigned-spans.conf if not overridden from the environment.</p>
<p><b>SPAN_ASSIGNMENTS_KEY</b></p>
<p>The default value for -k . Defaults to &quot;hwid&quot; if not overridden from the environment.</p>

 <h2>FILES</h2>
<p><b>/etc/dahdi/assigned-spans.conf</b></p>
<p>The default location for the configuration file.</p>
<p><b>/sys/bus/dahdi_devices/devices/<i>device</i></b></p>
<p>SysFS node for the device. In this directory reside the following files, among others:</p><p><b>location</b></p>
<p>The value of the device's location field.</p>
<p><b>assign_span, unassign_span, auto_assign</b></p>
<p>Write only files for the operations. Used by <b>add</b>, <b>remove</b> and <b>auto</b>, respectively.</p>
  <h2>SEE ALSO</h2>
<p>dahdi_span_types(8), <a href="/docs/linux/man/8-dahdi_genconf/">dahdi_genconf</a>(8), <a href="/docs/linux/man/8-dahdi_cfg/">dahdi_cfg</a>(8)</p>
 <h2>AUTHOR</h2>
<p>dahdi_span_assignments was written by Oron Peled. This manual page was written by Tzafrir Cohen. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
