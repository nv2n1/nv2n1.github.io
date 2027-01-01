---
title: "idevicenotificationproxy(1)"
name: "idevicenotificationproxy"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicenotificationproxy/"
description: "idevicenotificationproxy – Post or observe notifications on a device."
---

<p>idevicenotificationproxy – Post or observe notifications on a device.</p> <h2>SYNOPSIS</h2>
<pre><code>idevicenotificationproxy [OPTIONS] COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>Post or observe notifications on an iOS device from the command line.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>Target specific device by UDID.</dd> 
<dt><b>-i, --insecure</b></dt> 
<dd>Connect to insecure notification proxy (for non-paired devices).</dd> 
<dt><b>-n, --network</b></dt> 
<dd>Connect to network device.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable communication debugging.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Prints usage information.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Prints version information.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>post ID [ID...]</b></dt> 
<dd>post notification IDs to device and exit.</dd> 
<dt><b>observe ID [ID...]</b></dt> 
<dd>observe notification IDs in the foreground until CTRL+C or signal is received.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Martin Szulecki</p>
<p>Nikias Bassen</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>
