---

title: "ffado-dbus-server(1)"
name: "ffado-dbus-server"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffado-dbus-server/"
description: "dbus – expose the mixer features of connected FFADO devices through DBus"
---

<p>dbus – expose the mixer features of connected FFADO devices through DBus</p> <h2>SYNOPSIS</h2>
<pre><code>ffado-dbus-server [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ffado-dbus-server</b> exposes the mixer and control features of connected FFADO devices though a DBUS interface. The extent of support for controls on a given device depends entirely on the status of that device's FFADO driver.</p>
<p>By using DBus it is possible for control applications to be developed independently of FFADO. The DBus interface provided by <b>ffado-dbus-server</b> is used by <b>ffado-mixer</b> but there is no reason other implementations could not be written.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?, --help, --usage</b></dt> 
<dd>Show brief usage information and exit</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the program version and exit</dd> 
<dt><b>-q, -q, --quiet, --silent</b></dt> 
<dd>Don't produce any output</dd> 
<dt><b>-n, --node=ID</b></dt> 
<dd>Only expose the mixer of a device on a specific node with an ID of <i>ID</i></dd> 
<dt><b>-p, --port=NUM</b></dt> 
<dd>Specify use of IEEE1394 port <i>NUM</i></dd> 
<dt><b>-v, --verbose=LEVEL</b></dt> 
<dd>Produce verbose output. The higher the <i>LEVEL</i> the more verbose the messages. The some verbose messages may only be available of FFADO was compiled with debugging enabled.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffado-mixer/">ffado-mixer</a></b>(1)</p>
