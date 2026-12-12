---

title: "netmonitor(1)"
name: "netmonitor"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netmonitor/"
description: "netmonitor – Network Bandwidth Monitor"
---

<p> netmonitor &#8211; Network Bandwidth Monitor</p>
<h2>SYNOPSIS</h2>
<p> <code>netmonitor</code> <i>[options&#8230;..]</i> </p>
<h2>DESCRIPTION</h2>
<p> <code>netmonitor </code> is a console application that monitors network interfaces. It displays the transfer rate (upload and download) for each device and the data consumed by each device. The main features of netmon are low resource usage, a simple yet effective design, and an easy to understand tabular output. It displays values whose units change dynamically to scale with the value. Its compact display fits in a 9&#215;66 size terminal window. </p>
<h2>GENERAL OPTIONS</h2>
<dl>
<dt>--config</dt>
<dd> Starts the configuration program.</dd>
<dt>--compact</dt>
<dd> Removes the spacing lines between each devices.</dd>
<dt>--help</dt>
<dd> Displays the help menu. </dd>
</dl>
<h2>FORCE UNIT OPTIONS</h2>
<dl>
<dt>--forceTKB</dt>
<dd> Forces the total units to Kilobytes</dd>
<dt>--forceTMB</dt>
<dd> Forces the total units to Megabytes</dd>
<dt>--forceTGB</dt>
<dd> Forces the total units to Gigabytes</dd>
<dt>--forceRKB</dt>
<dd> Forces the data rate units to Kilobytes</dd>
<dt>--forceRMB</dt>
<dd> Forces the data rate units to Megabytes</dd>
<dt>--forceRGB</dt>
<dd> Forces the data rate units to Gigabytes </dd>
</dl>
<h2>BUGS</h2>
<p> Forcing a data rate that is to low for the data values will cause destortion to the display. </p>
<h2>AUTHOR</h2>
<p> Dwayne Hoy &lt;hellcat82 at iprimus dot com dot au&gt; </p>
