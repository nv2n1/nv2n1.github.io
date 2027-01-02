---
title: "pioneers(6)"
name: "pioneers"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pioneers/"
description: "pioneers – network implementation of Settlers of Catan"
---

<p>pioneers – network implementation of Settlers of Catan</p>
 <h2>SYNOPSIS</h2>
<pre><code>pioneers [ --server server ] [ --port port ] [ --name name ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pioneers</b> command.</p>
<p><b>Pioneers</b> is an implementation of the popular, award-winning &quot;Settlers of Catan&quot; board game for the GNOME desktop environment. It uses a client/server model for networked play of between two and eight players. You will need to connect to a machine running either <b>pioneers-server-gtk</b> or <b>pioneers-server-console</b> to play. An AI client, <b>pioneersai</b>, is also available.</p>
 <h2>OPTIONS</h2>
<p>Pioneers accepts the standard GTK+/GNOME commandline options, and the following options:</p>
<dl> 
<dt><b>-s, --server</b><i> server</i></dt> 
<dd>Hostname of the server</dd> 
<dt><b>-p, --port</b><i> port</i></dt> 
<dd>Portname of the server</dd> 
<dt><b>-n, --name</b><i> name</i></dt> 
<dd>Use this name for the player instead of the name in the settings file</dd> 
<dt><b>-v, --spectator</b></dt> 
<dd>Connect as spectator instead of as a player</dd> 
<dt><b>-m, --metaserver</b><i> metaserver</i></dt> 
<dd>Connect to this metaserver instead of the metaserver in the settings file</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn on debugging mode</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and quit  </dd>
</dl>
<p>When the server and port are both provided, the client automatically quits when the connection is broken.</p>
 <h2>ENVIRONMENT</h2>
<p>The default settings can be influenced with the following environment variable:</p>
<dl> 
<dt><b>PIONEERS_METASERVER</b></dt> 
<dd>The hostname of the metaserver. If it is not set, the default metaserver will be used.  </dd>
</dl> <h2>FILES</h2>
<p><b>/usr/share/games/pioneers/themes/*</b></p>
<p>Themes for display of the map. Each theme goes in a separate subdirectory.</p><p><b>/usr/share/pixmaps/pioneers/*</b></p><p>Icons</p><p><b>/usr/share/pixmaps/pioneers.png</b></p><p>Main icon</p><p><b>$XDG_CONFIG_HOME/pioneers</b></p><p>Saved settings</p><p><b>$XDG_DATA_HOME/pioneers/themes</b></p><p>Personal themes</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Steve Langasek &lt;vorlon@debian.org&gt;, and updated by Roland Clobus &lt;rclobus@rclobus.nl&gt;. Pioneers was written by Dave Cole &lt;dave@dccs.com.au&gt;, Andy Heroff &lt;aheroff@mediaone.net&gt;, and Roman Hodek &lt;roman@hodek.net&gt;, with contributions from many other developers on the Internet; see the AUTHORS file in the pioneers distribution for a complete list of contributing authors.</p>
 <h2>SEE ALSO</h2>
<p>More detailed user documentation is available in the online help.</p>
<p><b>pioneers-server-gtk(6)</b>, <b>pioneers-server-console(6)</b>, <b>pioneersai(6)</b></p>
