---

title: "kodi-send(1)"
name: "kodi-send"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kodi-send/"
description: "xbmc-send – program to send some action to Kodi"
---

<p> xbmc-send &#8211; program to send some action to Kodi</p>
<h2>SYNOPSIS</h2>
<p> xbmc-send [OPTION] <code>--action</code>=<i>ACTION</i></p>
<h2>DESCRIPTION</h2>
<p> This program is used for sending actions for Kodi. </p>
<p> Example</p>
<dl>
<dd> kodi-send <code>--host</code>=<i>192</i>.168.0.1 <code>--port</code>=<i>9777</i> <code>--action=</code>&quot;Quit&quot;</dd></dl>
<p> Options</p>
<dl>
<dt>-?, <code>--help</code></dt>
<dd> Display help message</dd>
<dt><code>--host</code>=<i>HOST</i></dt>
<dd> Choose what HOST to connect to (default=localhost)</dd>
<dt><code>--port</code>=<i>PORT</i></dt>
<dd> Choose what PORT to connect to (default=9777)</dd>
<dt><code>--action</code>=<i>ACTION</i></dt>
<dd> Sends an action to Kodi, this option can be added multiple times to create a macro. </dd>
</dl>
