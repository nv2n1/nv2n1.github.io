---
title: "netwatch(1)"
name: "netwatch"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netwatch/"
description: "Netwatch – Ethernet Internet Protocol Monitor"
---

<p>Netwatch – Ethernet Internet Protocol Monitor</p> <h2>SYNOPSIS</h2>
<pre><code>netwatch [ -h ] [-b] [-i dd.dd.dd.dd] [-m dd.dd.dd.dd] [-n] [ - t] [ -e ethnum ] [ -c netconfigfile ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Netwatch</i> examines all the packets travelling on an ethernet and analyses the IP packets. The information is tallied according to the source and destination hosts. An <i>ncurses</i> display indicates a dual-list status for all hosts. The left display refers to LOCAL hosts. The right list refers to REMOTE hosts. It is possible to examine statistics (counts) on number of packets, bytes, IP service type and last communication host for each host. Use the arrow keys (left and right) to change the display.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e ethnum</b></dt> 
<dd><b>ethnum</b> is the name of the ethernet device to attempt to run with <b>netwatch.</b> (e.g. <b>-e eth1</b> selects the <i>eth1</i> device rather than the default <i>eth0</i> device.</dd> 
<dt><b>-c confignetfile</b></dt> 
<dd>selects the name of the file which contains the <i>ifconfig</i> information. Note that this is not necessary since <b>netwatch</b> will use the route information from <b>/proc/net</b> to build all the information needed (without using ANY configuration file).</dd> 
<dt><b>-b</b></dt> 
<dd>For a transparent bridge, ignore every other packet... (older kernels)</dd> 
<dt><b>-i dd.dd.dd.dd</b></dt> 
<dd>Fake a local internet address for &quot;this&quot; machine... (useful in making <i>fake local net</i> for monitoring when combined with the <i>-m option</i> )</dd> 
<dt><b>-m dd.dd.dd.dd</b></dt> 
<dd>Fake the <i>netmask</i> which is used for the local net evaluation</dd> 
<dt><b>-n</b></dt> 
<dd>Do not resolve names (just display addresses)</dd> 
<dt><b>-h</b></dt> 
<dd>Simple help information</dd> 
<dt><b>-t</b></dt> 
<dd>Start Netwatch in TOP Mode (30 sec. startup delay)</dd>
</dl> <h2>USER COMMANDS</h2>
<p>The following description will attempt to clarify what keys <b>netwatch</b> understands. It is important to know that the program is <i>mode</i> dependent. This means commands may change depending on the current mode. The primary mode is <b>dual-list</b> mode. In this mode use</p>
<dl> 
<dt><b>&lt;tab&gt;</b></dt> 
<dd>key - switch scroll display to the other list (dual-lists). Look for <b>KEY.</b></dd> 
<dt><b>&lt;left&gt;</b></dt> 
<dd>key - Change display options (moving left through the options)</dd> 
<dt><b>&lt;right&gt;</b></dt> 
<dd>key - Change display options (moving right through the options)</dd> 
<dt><b>&lt;up&gt;</b></dt> 
<dd>key - Scroll to previous host page on the current list (see <b>KEY)</b> Change display options (moving right through the options)</dd> 
<dt><b>&lt;down&gt;</b></dt> 
<dd>key - Scroll to next host page on the current list (see <b>KEY)</b></dd> 
<dt><b>h</b></dt> 
<dd>key - gives help screen</dd> 
<dt><b>t</b></dt> 
<dd>key - Toggle TOP mode (where 30 sec update on busiest hosts)</dd> 
<dt><b>c</b></dt> 
<dd>key - Clear counts for all hosts</dd> 
<dt><b>n</b></dt> 
<dd>key - Clean the remote &amp; local host tables</dd> 
<dt><b>N</b></dt> 
<dd>key - Clean the remote OR local host tables (depends on which is current)</dd> 
<dt><b>L</b></dt> 
<dd>key - Produce LOG of current display entries (REMOTE or LOCAL)</dd> 
<dt><b>b</b></dt> 
<dd>key - Toggle display of BLUE entries (OLD)</dd> 
<dt><b>d</b></dt> 
<dd>key - Toggle display of DOMAIN entries (Name Server Queries)</dd> 
<dt><b>w</b></dt> 
<dd>key - Enter WATCH mode for viewing ROUTING stats and HOST packets</dd> 
<dt><b>&lt;F10&gt;, &lt;END&gt;</b></dt> 
<dd>or <b>q</b> key - Exits the program    </dd>
</dl> <h2>AUTHOR</h2>
<p><i>Gordon MacKay</i></p> <pre>		mackay@gmml.slctech.org</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) Gordon MacKay 1997, under GPL</p> <h2>BUGS</h2>
<p>Yes, but hopefully the program is better than it was...</p>
