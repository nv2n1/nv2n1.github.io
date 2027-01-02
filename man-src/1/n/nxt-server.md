---
title: "nxt-server(1)"
name: "nxt-server"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nxt-server/"
description: "nxt-server – Network server for the NXT brick"
---

<p>nxt-server – Network server for the NXT brick</p> <h2>SYNOPSIS</h2>
<pre><code>nxt-server [–backend NAME] [–config NAME] [–config-filename PATH] [–name NAME] [–host ADDRESS] [–server-host HOST] [–server-port PORT] [–filename FILENAME] [-p|–port PORT] [–log-level LEVEL]</code></pre><h2>DESCRIPTION</h2>
<p><b>nxt-server</b> serves an interface to a connected NXT brick over the network.</p>
<p>The NXT brick can be connected using USB, Bluetooth or over the network.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-p|–port <i>PORT</i></b></dt> 
<dd>Set the bind port. Same value must be given to the client using <b>–server-port</b> or inside Python code. Default port is 2727.</dd>
</dl><dl> 
<dt><b>--log-level</b><i> LEVEL</i></dt> 
<dd>Set the log level. One of <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b>, <b>ERROR</b>, or <b>CRITICAL</b>. Messages whose level is below the current log level will not be displayed.</dd>
</dl><h2>COMMON OPTIONS</h2>
<p>Those options are common to programs using NXT-Python.</p> <dl> 
<dt><b>--backend</b><i> NAME</i></dt> 
<dd>Enable given backend. Can be used several times to enable several backends. One of <b>usb</b>, <b>bluetooth</b>, <b>socket</b> or <b>devfile</b>.</dd> 
<dt><b>--config</b><i> NAME</i></dt> 
<dd>Name of configuration file section to use.</dd> 
<dt><b>--config-filename</b><i> PATH</i></dt> 
<dd>Path to configuration file. Can be used several times to use several configuration files.</dd> 
<dt><b>--name</b><i> NAME</i></dt> 
<dd>Name of NXT brick (for example: NXT). Useful to find the right brick if several bricks are connected.</dd> 
<dt><b>--host</b><i> ADDRESS</i></dt> 
<dd>Bluetooth address of the NXT brick (for example: 00:16:53:01:02:03).</dd> 
<dt><b>--server-host</b><i> HOST</i></dt> 
<dd>Server address or name to connect to when using <b>socket</b> backend.</dd> 
<dt><b>--server-port</b><i> PORT</i></dt> 
<dd>Server port to connect to when using <b>socket</b> backend.</dd> 
<dt><b>--filename</b><i> FILENAME</i></dt> 
<dd>Device filename (for example: <b>/dev/rfcomm0</b>), when using <i>~nxt.backend.devfile</i> backend.</dd>
</dl><p>See <b>nxt-python.conf(5)</b> documentation for better explanation of the options to find the NXT brick.</p> <h2>EXAMPLE</h2> <dl> 
<dt><b><b>nxt-server --host 00:16:53:01:02:03</b></b></dt> 
<dd>Starting the server on a computer connected to a NXT brick, accepting connection on default port 2727.</dd> 
<dt><b><b>nxt-test --server-host 192.168.1.2</b></b></dt> 
<dd>Assuming the first computer has address 192.168.1.2, remotely connect to the server to run a test.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>nxt-python.conf(5)</b></p>
<p>NXT-Python documentation &lt;&lt;https://ni.srht.site/nxt-python/latest/&gt;&gt;</p> <h2>Author</h2>
<p>This program is part of NXT-Python which is currently maintained by Nicolas Schodet.</p> <h2>Copyright</h2>
<p>2021-2025, Nicolas Schodet</p>
