---

title: "idevicename(1)"
name: "idevicename"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicename/"
description: "idevicename – Display the device name or set it to NAME if specified."
---

<p>idevicename – Display the device name or set it to NAME if specified.</p> <h2>SYNOPSIS</h2>
<pre><code>idevicename [OPTIONS] [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>Simple utility to manage the device name.</p>
<p>If called without any extra argument this tool will print the current device name.</p>
<p>If <b>NAME</b> is given the device name will be set to the name specified.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>target specific device by UDID.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable communication debugging.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information</dd> 
<dt><b>-v, --version</b></dt> 
<dd>prints version information.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Nikias Bassen</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>
