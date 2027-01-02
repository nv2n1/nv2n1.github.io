---
title: "pioneers-server-gtk(6)"
name: "pioneers-server-gtk"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pioneers-server-gtk/"
description: "pioneers-server-gtk – graphical game server for Pioneers"
---

<p>pioneers-server-gtk – graphical game server for Pioneers</p>
 <h2>SYNOPSIS</h2>
<pre><code>pioneers-server-gtk [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pioneers-server-gtk</b> command.</p>
<p><b>Pioneers</b> is an implementation of the popular, award-winning &quot;Settlers of Catan&quot; board game for the GNOME desktop environment. It uses a client/server model for networked play of between two and eight players. This program provides a GUI-configurable stand-alone server which you connect to from <b>pioneers</b> itself.</p>
 <h2>OPTIONS</h2>
<p>Pioneers accepts the standard GTK+ commandline options.</p>
 <h2>ENVIRONMENT</h2>
<p>The default settings of the server can be influenced with the following three environment variables:</p>
<dl> 
<dt><b>PIONEERS_METASERVER</b></dt> 
<dd>The hostname of the metaserver when no metaserver is specified in the user interface. (The settings file takes precedence)</dd> 
<dt><b>PIONEERS_SERVER_NAME</b></dt> 
<dd>The hostname of the server. If it is not set, the hostname is determined by <b><a href="/docs/linux/man/1-hostname/">hostname</a>(1)</b>. (The settings file takes precedence)</dd> 
<dt><b>PIONEERS_DIR</b></dt> 
<dd>The path to the game definition files. If it is not set, the default installation path will be used.  </dd>
</dl> <h2>FILES</h2>
<p><b>/usr/share/games/pioneers/*.game</b> and <b>$XDG_DATA_HOME/pioneers/*.game</b></p>
<p>Game definitions</p><p><b>/usr/share/pixmaps/pioneers-server.png</b></p><p>Game icon</p><p><b>$XDG_CONFIG_HOME/pioneers-server</b></p><p>Saved settings</p><p><b>/usr/share/games/pioneers/computer_names</b></p><p>A list of names the computer player can use</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Steve Langasek &lt;vorlon@debian.org&gt;, and updated by Roland Clobus &lt;rclobus@bigfoot.com&gt;. Pioneers was written by Dave Cole &lt;dave@dccs.com.au&gt;, Andy Heroff &lt;aheroff@mediaone.net&gt;, and Roman Hodek &lt;roman@hodek.net&gt;, with contributions from many other developers on the Internet; see the AUTHORS file in the pioneers distribution for a complete list of contributing authors.</p>
 <h2>SEE ALSO</h2>
<p><b>pioneers(6)</b>, <b>pioneers-server-console(6)</b>, <b>pioneersai(6)</b></p>
