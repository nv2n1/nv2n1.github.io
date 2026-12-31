---

title: "ideviceinfo(1)"
name: "ideviceinfo"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ideviceinfo/"
description: "ideviceinfo – Show information about the first connected device."
---

<p>ideviceinfo – Show information about the first connected device.</p> <h2>SYNOPSIS</h2>
<pre><code>ideviceinfo [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Show information about the first connected device.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s, --simple</b></dt> 
<dd>use a simple connection to avoid auto-pairing with the device.</dd> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>target specific device by UDID.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable communication debugging.</dd> 
<dt><b>-q, --domain NAME</b></dt> 
<dd>set domain of query to NAME. Default: None.</dd> 
<dt><b>-k, --key NAME</b></dt> 
<dd>only query key specified by NAME. Default: All keys.</dd> 
<dt><b>-x, --xml</b></dt> 
<dd>output information as xml plist instead of key/value pairs.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>prints version information.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Martin Szulecki</p>
<p>Man page written to conform with Debian by Julien Lavergne.</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>
