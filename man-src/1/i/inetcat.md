---
title: "inetcat(1)"
name: "inetcat"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inetcat/"
description: "inetcat – Opens a read/write interface via STDIN/STDOUT to a TCP port on a usbmux device"
---

<p>inetcat – Opens a read/write interface via STDIN/STDOUT to a TCP port on a usbmux device</p> <h2>SYNOPSIS</h2>
<pre><code>inetcat [OPTIONS] &lt;DEVICE_TCP_PORT&gt;</code></pre><h2>DESCRIPTION</h2>
<p>inetcat is a simple netcat-like tool that allows opening a read/write interface to a TCP port on a usbmux device and exposing it via STDIN/STDOUT.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>Target specific device by UDID. Note that if this option is <i>not</i> specified, inetcat will connect to the first device found.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>Connect to network device. The device needs to have WiFi sync enabled and needs to be paired with this computer for this to work. Please note that a device might close connections at any time to save power. This option will make inetcat connect to network attached devices only, unless <b>-l</b> is passed too (see below).</dd> 
<dt><b>-l, --local</b></dt> 
<dd>Connect to USB device. This is the default if no option is passed. If used together with <b>-n</b>, inetcat will first attempt a connection to a device attached via USB, and if not available attempt to reach a device via network.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Prints usage information.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Increase debug level.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Use ssh ProxyCommand to connect to a jailbroken iOS device via SSH:</p>
<p>$ ssh -oProxyCommand=&quot;inetcat 22&quot; root@localhost</p>
<p>Used in SSH config file to connect to iOS Device:</p>
<p>$ cat ~/.ssh/config Host myiphone <br/> User root <br/> ProxyCommand &quot;icat 22 UDID_of_my_iphone&quot; $ ssh myiphone</p>
 <h2>AUTHOR</h2>
<p>Adrien Guinet</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-iproxy/">iproxy</a>(1)</p> <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libusbmuxd</p>
