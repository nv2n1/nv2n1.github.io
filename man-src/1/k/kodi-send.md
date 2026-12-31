---

title: "kodi-send(1)"
name: "kodi-send"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kodi-send/"
description: "xbmc-send – program to send some action to Kodi"
---

<p>xbmc-send – program to send some action to Kodi</p> <h2>SYNOPSIS</h2>
<pre><code>xbmc-send [OPTION] --action=ACTION</code></pre><h2>DESCRIPTION</h2>
<p>This program is used for sending actions for Kodi.</p>
<p>Example</p>
<dl> 
 
<dd>kodi-send <b>--host</b>=<i>192</i>.168.0.1 <b>--port</b>=<i>9777</i> <b>--action=</b>&quot;Quit&quot;</dd>
</dl>
<p>Options</p>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Display help message</dd> 
<dt><b>--host</b>=<i>HOST</i></dt> 
<dd>Choose what HOST to connect to (default=localhost)</dd> 
<dt><b>--port</b>=<i>PORT</i></dt> 
<dd>Choose what PORT to connect to (default=9777)</dd> 
<dt><b>--action</b>=<i>ACTION</i></dt> 
<dd>Sends an action to Kodi, this option can be added multiple times to create a macro.  </dd>
</dl>
