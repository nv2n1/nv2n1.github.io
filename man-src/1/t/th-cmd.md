---
title: "th-cmd(1)"
name: "th-cmd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-th-cmd/"
description: "th-cmd – triggerhappy commander"
---

<p>th-cmd -- triggerhappy commander</p> <h2>SYNOPSIS</h2>
<pre><code>th-cmd --socket &lt;socket&gt; [--passfd] [--tag &lt;foo&gt;] [--clear|--enable|--disable|--mode &lt;mode&gt;|--quit|--udev|--add &lt;devices...&gt;|--remove &lt;devices...&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This program is used to issue commands to a running triggerhappy daemon. It utilizes an unix domain socket bound by the daemon.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--socket</b> <i>socket</i></dt> 
<dd>The socket file opened by the running triggerhappy daemon instance.</dd> 
<dt><b>--add</b> <i>&lt;devices...&gt;</i></dt> 
<dd>Instruct the running daemon to open the input devices specified on the command line</dd> 
<dt><b>--remove</b> <i>&lt;devices...&gt;</i></dt> 
<dd>Remove specified devices from the running daemon.</dd> 
<dt><b>--clear</b></dt> 
<dd>Remove all devices from the running daemon.</dd> 
<dt><b>--udev</b></dt> 
<dd>Deduce operation and device name from udev environment (for use in udev rules).</dd> 
<dt><b>--disable</b></dt> 
<dd>Disable the execution of triggers.</dd> 
<dt><b>--enable</b></dt> 
<dd>Re-enable the execution of triggers.</dd> 
<dt><b>--mode</b> <i>&lt;newmode&gt;</i></dt> 
<dd>Change the mode of the triggerhappy daemon to <i>&lt;newmode&gt;</i>. If no new mode is specified, the daemon switches to default mode.</dd> 
<dt><b>--quit</b></dt> 
<dd>Terminate the triggerhappy daemon.</dd> 
<dt><b>--passfd</b></dt> 
<dd>Instead of instructing the daemon to open the device, open the device and pass the file descriptor to the daemon. This allows the adding of new devices to a daemon having dropped its privileges, however the th-cmd process must have access to the device file.</dd> 
<dt><b>--grab</b></dt> 
<dd>Grab the device; the triggerhappy daemon will try to get exclusive access to the device, other applications will not receive the events emitted by it.</dd> 
<dt><b>--tag</b> <i>foo</i></dt> 
<dd>Label the added device with the tag <i>&lt;foo&gt;</i>; this can be used to limit the scope of event handlers to a subset of input devices.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stefan Tomanek &lt;stefan.tomanek+th@wertarbyte.de&gt;</p>
