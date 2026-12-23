---

title: "airscan-discover(1)"
name: "airscan-discover"
section: "1"
letter: "a"
url: "/docs/linux/man/1-airscan-discover/"
description: "airscan-discover – Discover sane-airscan compatible scanners"
---

<p><b>airscan-discover</b> - Discover sane-airscan compatible scanners</p> <h2>SYNOPSIS</h2>
<pre><code>airscan-discover [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>airscan-discover</b> is a command-line tool to find eSCL and WSD scanners on a local network</p>
<p>It uses Avahi to discover DNS-SD devices and its own implementation of WS-Discovery to discover WSD devices.</p>
<p>On success, it outputs a fragment of sane-airscan configuration file, that can be directly added to <b>/etc/sane.d/airscan.conf</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-test-fast</b> or <b>--test-fast</b></dt> 
<dd>Fast discovery mode (see ane-airscan(5) for details)</dd> 
<dt><b>-test-auto</b> or <b>--test-auto</b></dt> 
<dd>Automatic protocol selection (see ane-airscan(5) for details)</dd> 
<dt><b>-d</b></dt> 
<dd>Print debug messages to console</dd> 
<dt><b>-t</b></dt> 
<dd>Write a very detailed protocol trace to <b>airscan-discover-zeroconf.log</b> and <b>airscan-discover-zeroconf.tar</b></dd> 
<dt><b>-h</b></dt> 
<dd>Print help screen</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>airscan-discover-zeroconf.log</b></dt> 
<dd>Protocol trace</dd> 
<dt><b>airscan-discover-zeroconf.tar</b></dt> 
<dd>Non-textual messages, if any, saved here. Textual (i.e., XML) messages included directly into the .log file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sane(7), <a href="/docs/linux/man/5-sane-airscan/">sane-airscan</a>(5)</b></p> <h2>AUTHOR</h2>
<p>Alexander Pevzner &lt;pzz@apevzner.com&gt;</p>
