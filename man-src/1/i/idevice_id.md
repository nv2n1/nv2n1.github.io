---

title: "idevice_id(1)"
name: "idevice_id"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevice_id/"
description: "idevice_id – List attached devices or print device name of given device."
---

<p>idevice_id – List attached devices or print device name of given device.</p> <h2>SYNOPSIS</h2>
<pre><code>idevice_id [OPTIONS] [UDID]</code></pre><h2>DESCRIPTION</h2>
<p><b>idevice_id</b> prints a list of attached devices. If a UDID is given, the name of the connected device with that UDID will be retrieved.</p>
<p>Without any options, <b>idevice_id</b> will list all available devices, USB and network. The output can be further controlled with the following OPTIONS.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l, --list</b></dt> 
<dd>List UDIDs of all devices attached via USB.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>List UDIDs of all devices available via network.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable communication debugging.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Prints usage information.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Prints version information.</dd>
</dl> <h2>AUTHOR</h2>
<p>Nikias Bassen</p>
<p>Man page written to conform with Debian by Julien Lavergne.</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>
