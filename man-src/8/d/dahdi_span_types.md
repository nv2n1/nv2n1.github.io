---
title: "dahdi_span_types(8)"
name: "dahdi_span_types"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dahdi_span_types/"
description: "dahdi_span_types – set line modes of DAHDI spans before assignment"
---

<p>dahdi_span_types – set line modes of DAHDI spans before assignment</p> <h2>SYNOPSIS</h2>
<pre><code>dahdi_span_types [options] &lt;list|dumpconfig|compare|set&gt; [devpath ...]</code></pre><h2>DESCRIPTION</h2>
<p>The span type (the line mode: E1/T1/J1) must be set to a span before DAHDI assigns it a span number, as E1 spans use more channels. <b>dahdi_span_types</b> applies the span type configuration to an un-assigned span.</p>
<p>Using it only makes sense when the kernel module parameter <b>dahdi.auto_assign_span</b> is unset, otherwise DAHDI automatically assign span numbers during device registration.</p>
<p><b>dahdi_span_types</b> takes a command and an optional list of devices. If no device is given, the command is applied to all devices.</p>
<p>The device is marked as a path in the SysFS tree.</p>
 <h2>OPTIONS</h2>
<p><b>-h|--help</b></p>
<p>Output usage message and exit</p>
<p><b>-n|--dry-run</b></p>
<p>During <b>&quot;set&quot;</b> operation, only show what would be done, without actually changing anything.</p>
<p><b>-v|--verbose</b></p>
<p>During <b>&quot;set&quot;</b> operation, show the actions that are being performed.</p>
<p><b>--line-mode=</b><i>&lt;E1|T1|J1&gt;</i></p>
<p>During <b>&quot;dumpconfig&quot;</b> operation, force special generation mode:</p><ul> <li>First, generates a &quot;wildcard&quot; entry with the fiven <b>line-mode</b>.</li> <li>Comment out all span entries. Each of them may be manually un-commented to override the &quot;wildcard&quot;.</li>
</ul>  <h2>SUB-COMMANDS</h2>
<p><b>set</b></p>
<p>Reads settings from <b>span-types.conf</b> and applies them to the device(s) specified in the command line (or all devices, if none specified).</p>
<p><b>compare</b></p>
<p>Compare the settings on the system to those in the configuration file. For each line that applies to a device on the system, print it if the value to be set and the active value on the system differ.</p><p>The exit status is 0 if there is no difference and non-zero if a difference was detected.</p> <p><b>list</b></p>
<p>List line modes for all spans in the system which may be set with dahdi_span_types (E1/T1/J1 spans).</p>
<p><b>dumpconfig</b></p>
<p>List types for the spans in a format fit to be used in <b>span-types.conf</b>. Use this to generate a configuration file after you have (perhaps manually) set all existing spans.</p><p><b>dahdi_genconf spantypes</b> uses this command internally.</p>  <h2>CONFIGURATION</h2> <h3>General structure</h3>
<p><b>span-types.conf</b> is a file with lines specifying line modes of spans.</p>
<p>Empty lines or lines beginning with '#' are ignored.</p>
<p>Each line is in the format of:</p>
<p><i>ID		spanspec ...</i></p>
<p>The <i>ID</i> field specifies the DAHDI device and the <i>spanspecs</i> define the line modes of its spans. A line may have multiple <i>spanspecs</i> in a single line (though dumpconfig generates a configuration with one per line).</p>
 <h3>Span Identifier</h3>
<p>A DAHDI device may be specified either by a hardware identifier (a software readable serial number or whatever) or the location in which it is installed on the system. The former makes it simpler to change connector / slot whereas the latter makes it simpler to replace a unit.</p>
<p>The value in this field is matched (when the command <b>set</b> is used) to the following values:</p>
<p> <br/> <i>hwid</i> <br/> <b>@</b><i>location</i> <br/> <i>devpath</i></p>
<p>See above for their descriptions. The value may include shell wildcards: *, ? and [], which are used in the match. The values to be matched are first cleaned up: '!' is replaced with '/' and any character not in &quot;a-zA-Z0-9/:.-&quot; is replaced by &quot;_&quot;.</p>
<p>Note that while span-types.conf allows an arbitrarily-complex combination of E1, J1 and T1 ports, it would normally have just a single wildcard line setting the line mode (the first line in the example below).</p>
 <h3>Span Specification</h3>
<p>Each line should have one or more span specifications: this is the value used to set span type with DAHDI in the SysFS interface. A specification has two colon-separated fields:</p>
<p><i>rel_span_no:span_type</i></p>
<p>for instance, the following are four span specifications specify ports 1 and 2 as E1 and ports 3 and 4 as T1: [12]:E1 [34]:T1 .</p>
<p><b>rel_span_no</b></p>
<p>The relative number of the span in the device. E.g.: port number. This field may contain shell wildcards (*, ? and [])</p>
<p><b>span_type</b></p>
<p>E1/T1/J1</p>
 <h3>Multiple matches</h3>
<p>During <b>set</b> operation, the <b>dahdi_span_types</b> applies all matching settings to a span. This is done in the order of lines in the configuration files.</p>
<p>Thus, if there are multiple matches to a span -- the last match will <i>win</i> (all will be applied to the kernel in order. The last one in the file will be applied last).</p>
<p>Example:</p>
<pre>*             *:T1      # All spans on all devices will be T1
usb:X1234567  [34]:E1   # Except spans 3,4 on the device which will be E1
</pre>

 <h2>ENVIRONMENT</h2>
<p><b>DAHDICONFDIR</b></p>
<p>The directory in which span-types.conf resides. /etc/dahdi if not overridden from the environment.</p>
<p><b>DAHDISPANTYPESCONF</b></p>
<p>The path to span-types.conf resides. /etc/dahdi/span-types.conf if not overridden from the environment.</p>

 <h2>FILES</h2>
<p><b>/etc/dahdi/span-types.conf</b></p>
<p>The default location for the configuration file.</p>
<p><b>/sys/bus/dahdi_devices/devices/<i>device</i></b></p>
<p>SysFS node for the device. In this directory reside the following files, among others:</p><p><b>spantype</b></p>
<p>read/write file. Reading from it returns current configuration for spans of the device. Span-specifications can be written to it to change line modes (but only for a span that is not assigned yet).</p>

 <h2>SEE ALSO</h2>
<p>dahdi_span_assignments(8), <a href="/docs/linux/man/8-dahdi_genconf/">dahdi_genconf</a>(8), <a href="/docs/linux/man/8-dahdi_cfg/">dahdi_cfg</a>(8)</p>
 <h2>AUTHOR</h2>
<p>dahdi_span_types was written by Oron Peled. This manual page was written by Tzafrir Cohen. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
