---

title: "idevicedebug(1)"
name: "idevicedebug"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicedebug/"
description: "idevicedebug – Interact with the debugserver service of a device."
---

<p>idevicedebug – Interact with the debugserver service of a device.</p> <h2>SYNOPSIS</h2>
<pre><code>idevicedebug [OPTIONS] COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>Interact with the debug service of a device. Currently the only implemented command is &quot;run&quot; and allows execution of developer apps and watch the stdout/stderr of the process.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>target specific device by UDID.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device.</dd> 
<dt><b>-e, --env NAME=VALUE</b></dt> 
<dd>set environment variable NAME to VALUE.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable communication debugging.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>prints version information.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>run BUNDLEID [ARGS...]</b></dt> 
<dd>run app with BUNDLEID and optional ARGS on device.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Martin Szulecki</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>
