---
title: "nxt-test(1)"
name: "nxt-test"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nxt-test/"
description: "nxt-test – Test the NXT-Python setup"
---

<p>nxt-test – Test the NXT-Python setup</p> <h2>SYNOPSIS</h2>
<pre><code>nxt-test [–backend NAME] [–config NAME] [–config-filename PATH] [–name NAME] [–host ADDRESS] [–server-host HOST] [–server-port PORT] [–filename FILENAME] [–no-sound] [–log-level LEVEL]</code></pre><h2>DESCRIPTION</h2>
<p><b>nxt-test</b> tests connection with a NXT brick. It allows one to debug the NXT-Python setup.</p>
<p>The NXT brick can be connected using USB, Bluetooth or over the network.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--no-sound</b></dt> 
<dd>Be quiet, disable the sound test.</dd> 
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
</dl><p>See <b>nxt-python.conf(5)</b> documentation for better explanation of the options to find the NXT brick.</p> <h2>EXAMPLES</h2>
<p>Running for a NXT brick connected using USB:</p> 
<pre>$ nxt-test
Finding brick...
NXT brick name: NXT
Host address: 00:16:53:01:02:03
Bluetooth signal strengths: (0, 0, 0, 0)
Free user flash: 48480
Protocol version 1.124
Firmware version 1.29
Battery level 8433 mV
Play test sound...done
</pre>
<p>To report problems, please enable debug logs:</p> 
<pre>$ nxt-test --log-level DEBUG
</pre>
<p>When debugging Bluetooth connection problems, try to give the address explicitly:</p> 
<pre>$ nxt-test --log-level DEBUG --host 00:16:53:01:02:03
</pre>
<p>The address can be found in the “Settings” menu, under “NXT Version” screen, it is the last line labeled “ID”. Add the colon to separate each pair of digits.</p> <h2>SEE ALSO</h2>
<p><b>nxt-python.conf(5)</b></p>
<p>NXT-Python documentation &lt;&lt;https://ni.srht.site/nxt-python/latest/&gt;&gt;</p> <h2>Author</h2>
<p>This program is part of NXT-Python which is currently maintained by Nicolas Schodet.</p> <h2>Copyright</h2>
<p>2021-2025, Nicolas Schodet</p>
