---
title: "bandwidthd.conf(5)"
name: "bandwidthd-conf"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bandwidthd-conf/"
description: "bandwidthd.conf – configuration file for bandwidthd"
---

<p>bandwidthd.conf – configuration file for bandwidthd</p> <h2>DESCRIPTION</h2>
<p>The file, <i>/etc/bandwidthd/bandwidthd.conf</i>, is read by bandwidthd when started. It contains a small set of tunable options for bandwidthd features that can be adjusted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>subnet</b><i> &lt;network&gt; &lt;netmask&gt;</i></dt> 
<dd>Subnet to log traffic for.</dd> 
<dt><b>dev</b><i> &lt;device&gt;</i></dt> 
<dd>Device to listen on.</dd> 
<dt><b>skip_intervals</b><i> &lt;n&gt;</i></dt> 
<dd>Number on intervals (2.5 minute) to skip between graphing. Default 0.</dd> 
<dt><b>graph_cutoff</b><i> &lt;kilobytes-minimum&gt;</i></dt> 
<dd>Number of kilobytes required before drawing a graph for a host. Default 1024.</dd> 
<dt><b>promiscuous</b><i> &lt;bool&gt;</i></dt> 
<dd>Put device in promisc (&quot;eavesdropping&quot;) mode. Default true.</dd> 
<dt><b>output_cdf</b><i> &lt;bool&gt;</i></dt> 
<dd>Write logfiles for analyzed traffic. Default false.</dd> 
<dt><b>recover_cdf</b><i> &lt;bool&gt;</i></dt> 
<dd>Recover from logfiles after restart. Default false. <br/> <b>Warning:</b> This can take very long time if the logfiles are big. <br/> Enabling this and having bandwidthd start on system start might be a bad idea. It will delay your possibilities to log in locally since it's not done in the background.</dd> 
<dt><b>filter</b><i> &lt;pcap-filter-rule&gt;</i></dt> 
<dd>Pcap filter rule to use. Always include &quot;ip&quot; to avoid weird problems. Default &quot;ip&quot;.</dd> 
<dt><b>graph</b><i> &lt;bool&gt;</i></dt> 
<dd>Write graphs and html for analyzed traffic. Default true.</dd> 
<dt><b>meta_refresh</b><i> &lt;seconds&gt;</i></dt> 
<dd>Number of seconds before html-page reloads. 0 to disable. Default 150.</dd>
</dl> <h2>FILES</h2>
<pre>/etc/bandwidthd/bandwidthd.conf	- configuration file.
/etc/init.d/bandwidthd			- startscript.</pre> <h2>SEE ALSO</h2>
<p>bandwidthd(8)</p>
<p>Furter information available at the website: <br/> <i>http://bandwidthd.sourceforge.net</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by Andreas Henriksson &lt;andreas@fatal.se&gt;, for the Debian GNU/Linux system.</p>
