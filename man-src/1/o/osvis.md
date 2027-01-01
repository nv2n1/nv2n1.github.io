---
title: "osvis(1)"
name: "osvis"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osvis/"
description: "osvis – visualize high-level system activity"
---

<p><b>osvis</b> - visualize high-level system activity</p> <h2>SYNOPSIS</h2>
<pre><code>osvis [-V] [-b bytes] [-d activity] [-i ops] [-m packets] [pmview options] [interface ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>osvis</b> displays an high-level overview of performance statistics collected from the Performance Co-Pilot (<b><a href="/docs/linux/man/1-pcp/">PCP</a></b>(1)) infrastructure. The display is modulated by the values of the performance metrics retrieved from the target <i>host</i> (which is running <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1)) or from the PCP archive log identified by <i>archive</i>. The display is updated every <i>interval</i> seconds (default 2 seconds).</p>
<p>As in all <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) scenes, when the mouse is moved over one of the bars, the current value and metric information for that bar will be shown in the text box near the top of the display. The height and/or color of the bars is proportional to the performance metric values relative to the maximum expected activity, as controlled by the <b>-d</b>, <b>-i</b> and <b>-m</b> options (see below).</p>
<p>The bars in the <b>osvis</b> scene represent the following information:</p>
<dl> 
<dt><b>CPU</b></dt> 
<dd>This column shows CPU utilization, aggregated over all CPUs.</dd> 
<dt><b>Disk</b></dt> 
<dd>The first stack is the rate of disk read and write operations aggregated over all disk spindles. The second bar is the average time the disks are busy, which approximates average time utilization of all disks.</dd> 
<dt><b>Disk Controllers</b></dt> 
<dd>The average time the disks were busy on each controller, which approximates the average time utilization of all disks on each controller.</dd> 
<dt><b>Load</b></dt> 
<dd>The three bars represent the average load for the past 1, 5 and 15 minutes. This is normalized by twice the number of CPUs on the machine.</dd> 
<dt><b>Mem</b></dt> 
<dd>The stack shows memory utilization by breaking down real memory into kernel, file system and user usage. The memory utilization metrics (<i>mem.util</i>) may not be available on all hosts, so <b>Mem</b> may only show the amount of free memory as a single bar on some hosts.</dd> 
<dt><b>Network Input</b></dt> 
<dd>The two rows of bars show the input byte rate and the input packet rate for each network interface, except loopback and slip interfaces.</dd> 
<dt><b>Network Output</b></dt> 
<dd>The two rows of bars show the output byte rate and the output packet rate for each network interface, except for loopback and slip interfaces.</dd>
</dl> <h2>COMMAND LINE OPTIONS</h2>
<p>If any optional <i>interface</i> arguments are specified in the command line, then just the network interfaces matching the <i>interface</i> arguments will appear in the <b>Network Input</b> and <b>Network Output</b> sections. By default, all interfaces will be used. The <i>interface</i> arguments are used as patterns for <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) matching against the interface names, so <b>ec</b> would select all external Ethernet interfaces for a Challenge S.</p>
<p><b>osvis</b> uses <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1), and so the user interface follows that described for <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1), which in turn displays the scene within an Inventor examiner viewer.</p>
<p><b>osvis</b> passes most command line options to <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1). Therefore, the command line options <b>-A</b>, <b>-a</b>, <b>-C</b>, <b>-h</b>, <b>-n</b>, <b>-O</b>, <b>-p</b>, <b>-S</b>, <b>-t</b>, <b>-T</b>, <b>-x</b>, <b>-Z</b> and <b>-z</b>, and the user interface are described in the <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) man page.</p>
<p>Options specific to <b>osvis</b> are:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Controls the maximum expected network throughput, in bytes. The default value is 65536 bytes.</dd> 
<dt><b>-d</b></dt> 
<dd>Controls the maximum expected disk utilization, as a percentage. The default value is 30%.</dd> 
<dt><b>-i</b></dt> 
<dd>Controls the maximum (normalization) value for the disk read and write rates. The default value is 100 operations/second.</dd> 
<dt><b>-m</b></dt> 
<dd>Controls the maximum (normalization) value for the packet input and packet output rates. The default value is 750 packets/second.</dd> 
<dt><b>-V</b></dt> 
<dd>The derived configuration file for <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) is written on standard output. This may be saved and used directly with <b>pmview</b> if the user wishes to customize the display, or modify some of the normalization parameters.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_VAR_DIR/pmns/</b><i>*</i></dt> 
<dd>default PMNS specification files</dd> 
<dt><b>$PCP_VAR_DIR/config/pmlogger/config.osvis</b></dt> 
<dd><b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration file that can be used to create a PCP archive suitable for display with <b>osvis</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b>pcp.conf</b>(4).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1), <b>pcp.conf</b>(4), <b>pcp.env</b>(4) and <b>pmlaunch</b>(5).</p> <h2>DIAGNOSTICS</h2>
<p><b>osvis</b> will silently remove those blocks from the scene whose metrics are not available from the live host or the archive.</p>
