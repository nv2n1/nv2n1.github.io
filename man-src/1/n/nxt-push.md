---
title: "nxt-push(1)"
name: "nxt-push"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nxt-push/"
description: "nxt-push – Push files to a NXT brick"
---

<p>nxt-push – Push files to a NXT brick</p> <h2>SYNOPSIS</h2>
<pre><code>nxt-push [–backend NAME] [–config NAME] [–config-filename PATH] [–name NAME] [–host ADDRESS] [–server-host HOST] [–server-port PORT] [–filename FILENAME] [–log-level LEVEL] FILE…</code></pre><h2>DESCRIPTION</h2>
<p><b>nxt-push</b> uploads files to a connected NXT brick file system.</p>
<p>The NXT brick can be connected using USB, Bluetooth or over the network.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><i>FILE</i>…</b></dt> 
<dd>Names of files to send to the NXT brick.</dd>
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
<dt><b><b>nxt-push --host 00:16:53:01:02:03 MotorControl22.rxe</b></b></dt> 
<dd>Sends the <b>MotorControl22.rxe</b> file to a connected NXT using its Bluetooth address to find it.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>nxt-python.conf(5)</b></p>
<p>NXT-Python documentation &lt;&lt;https://ni.srht.site/nxt-python/latest/&gt;&gt;</p> <h2>Author</h2>
<p>This program is part of NXT-Python which is currently maintained by Nicolas Schodet.</p> <h2>Copyright</h2>
<p>2021-2025, Nicolas Schodet</p>
