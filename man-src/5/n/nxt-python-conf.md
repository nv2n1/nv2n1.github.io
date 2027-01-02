---
title: "nxt-python.conf(5)"
name: "nxt-python-conf"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nxt-python-conf/"
description: "nxt-python.conf – NXT-Python configuration file"
---

<p>nxt-python.conf – NXT-Python configuration file</p> <h2>DESCRIPTION</h2>
<p>The NXT-Python configuration files allow you to define the NXT bricks you want to connect to, so that you do not need to give the needed argument for every scripts.</p>
<p>You can place a <b>.nxt-python.conf</b> in your home directory, or in the current directory. You can also explicitly give configuration file name to the invoked script or function.</p> <h2>FORMAT</h2>
<p>The configuration format is a INI-style format. It consists of several sections introduced by the section name in square brackets on its line. Each section contains a set of key/value pairs. The key and value are separated by a equal sign (‘=’).</p>
<p>Configuration may include comments which are introduced by a ‘#’ character.</p>
<p>When looking for a brick, you can request NXT-Python to use a specific section, or <b>[default]</b> if not specified. If the section is missing, or if a value is missing, the <b>[DEFAULT]</b> section (note the uppercase) is used as a fallback.</p>
<p>The following values can be defined:</p> <dl> 
<dt><b>backends</b></dt> 
<dd>This is the space separated list of backends to use to find and connect to the brick. When not specified, a default list of backends is used:</dd>
</dl> <ul> <li><b>devfile</b> if <b>filename</b> is given,</li> <li><b>socket</b> if <b>server_host</b> or <b>server_port</b> is given,</li> <li><b>usb</b> and,</li> <li><b>bluetooth</b>.</li>
</ul>
<dl> 
<dt><b>name</b></dt> 
<dd>Brick name which is used to find the brick (for example: NXT). The brick name can be configured using the NXT brick menus.</dd> 
<dt><b>host</b></dt> 
<dd>Bluetooth address which is used to find the brick (for example: 00:16:53:01:02:03). When using Bluetooth backend, this allows a direct connection without having to scan to find the brick. For other backends, it can be used to select the right brick when several bricks are found. <p>The address can be found in the “Settings” menu, under “NXT Version” screen, it is the last line labeled “ID”. Add the colon to separated each pair of digits.</p> </dd> 
<dt><b>server_host</b></dt> 
<dd>Server address or name (example: 192.168.1.3, or localhost). <p>This is used by the <b>socket</b> backend.</p> <p>The server is provided by the <b>nxt-server(1)</b> command.</p> </dd> 
<dt><b>server_port</b></dt> 
<dd>Server connection port (default: 2727). <p>This is used by the <b>socket</b> backend.</p> <p>The server is provided by the <b>nxt-server(1)</b> command.</p> </dd> 
<dt><b>filename</b></dt> 
<dd>Device file name (default is platform specific). <p>This is used by the <b>devfile</b> backend to locate the RFCOMM device file.</p> <p>Please see NXT-Python documentation for more details on how to use this.</p> </dd> 
<dt><b>Other values</b></dt> 
<dd>Other values are passed as-is to backends.</dd>
</dl><h2>EXAMPLE</h2>
<p>Given the following configuration file:</p> 
<pre>[DEFAULT]
# Defines a fallback for every configuration name.
backends = usb
[default]
# My default NXT, sitting on my desk.
host = 00:16:53:01:02:03
name = NXT
[lab]
# When working at the lab, use my second NXT.
name = NXT2
[robot]
# Use Bluetooth for my third NXT, which is embedded in a robot, but try USB
# first as this is faster.
backends = usb bluetooth
host = 00:16:53:aa:bb:cc
name = ROBOT
</pre>
<p>When using the command line, NXT-Python will connect to my default NXT if I do not give more options:</p> 
<pre>$ nxt-test
Finding brick...
NXT brick name: NXT
...
</pre>
<p>I can request to connect to my robot NXT brick like this:</p> 
<pre>$ nxt-test --config robot
Finding brick...
NXT brick name: ROBOT
...
</pre>
<p>Or when using a script:</p> 
<pre>import nxt.locator
b = nxt.locator.find(config=&quot;robot&quot;)
</pre>
<h2>FILES</h2> <dl> 
<dt><b><b>$HOME/.nxt-python.conf</b></b></dt> 
<dd>Per user configuration file.</dd> 
<dt><b><b>.nxt-python.conf</b></b></dt> 
<dd>Configuration file in current directory.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>nxt-test(1)</b></p>
<p>NXT-Python documentation &lt;&lt;https://ni.srht.site/nxt-python/latest/&gt;&gt;</p> <h2>Author</h2>
<p>This program is part of NXT-Python which is currently maintained by Nicolas Schodet.</p> <h2>Copyright</h2>
<p>2021-2025, Nicolas Schodet</p>
