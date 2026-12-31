---

title: "idevicedebugserverproxy(1)"
name: "idevicedebugserverproxy"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicedebugserverproxy/"
description: "idevicedebugserverproxy – Remote debugging proxy."
---

<p>idevicedebugserverproxy – Remote debugging proxy.</p> <h2>SYNOPSIS</h2>
<pre><code>idevicedebugserverproxy [OPTIONS] [PORT]</code></pre><h2>DESCRIPTION</h2>
<p>Proxy a debugserver connection from a device for remote debugging. After starting up, clients can connect to PORT and communicate with the remote debugserver using the LLVM remote serial debugging protocol. Thus connecting using LLDB or a LLVM based gdb to this port would allow remote debugging. The developer disk image needs to be mounted for this service to be available.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>target specific device by UDID.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device.</dd> 
<dt><b>-l, --lldb</b></dt> 
<dd>Enable lldb support.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable communication debugging.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>prints version information.  </dd>
</dl> <h2>USAGE</h2>
<dl> 
<dt><b>PORT</b></dt> 
<dd>The port under which the proxy should listen for connections from clients. If omitted, the next available port will be used and printed to stdout.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Martin Szulecki</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>
