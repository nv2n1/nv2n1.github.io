---
title: "pioneers-server-console(6)"
name: "pioneers-server-console"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pioneers-server-console/"
description: "pioneers-server-console – command-line game server for Pioneers"
---

<p>pioneers-server-console – command-line game server for Pioneers</p>
 <h2>SYNOPSIS</h2>
<pre><code>pioneers-server-console [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pioneers-server-console</b> command.</p>
<p><b>Pioneers</b> is an implementation of the popular, award-winning &quot;Settlers of Catan&quot; board game for the GNOME desktop environment. It uses a client/server model for networked play of between two and eight players. This program provides a console-only server that <b>pioneers</b> clients can connect to.</p>
 <h2>OPTIONS</h2> <h3>Application options</h3>
<p><b>-g,--game-title</b><i> game title</i> Load the ruleset specified by <i>game title</i>. The title can be found in the *.game files. You need quotes for titles with spaces.</p>
<dl> 
<dt><b>--file</b><i>filename</i></dt> 
<dd>Load the ruleset in the file <i>filename</i>.</dd> 
<dt><b>-p,--port</b><i> port</i></dt> 
<dd>Use port <i>port</i> for player connections.</dd> 
<dt><b>-P,--players</b><i> num</i></dt> 
<dd>Start a game for <i>num</i> total players (including computer players).</dd> 
<dt><b>-v,--points</b><i> points</i></dt> 
<dd>Specify the number of &quot;victory points&quot; required to win the game.</dd> 
<dt><b>-R,--seven-rule</b><i>[0|1|2]</i></dt> 
<dd>&quot;Sevens rule&quot;: Specify gameplay behavior when a player rolls a seven. A value of <i>0</i> (the default) means that rolling a seven always moves the robber. A value of <i>1</i> requires the player to re-roll if a seven is rolled on the first two turns. A value of <i>2</i> means the player always re-rolls.</dd> 
<dt><b>-T,--terrain</b><i>[0|1]</i></dt> 
<dd>Choose a terrain type: <i>0</i> for the default, or <i>1</i> for random terrain.</dd> 
<dt><b>-c,--computer-players</b><i> num</i></dt> 
<dd>Start up <i>num</i> computer players.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.  </dd>
</dl> <h3>Metaserver options</h3>
<dl> 
<dt><b>-r,--register</b></dt> 
<dd>Register with a metaserver. The metaserver to use can be overridden with the <b>-m</b> option. Default metaserver: pioneers.debian.net</dd> 
<dt><b>-m,--metaserver</b><i> metaserver</i></dt> 
<dd>Register this server with the metaserver at the specified address.</dd> 
<dt><b>-n, --hostname</b><i> hostname</i></dt> 
<dd>Use this hostname instead of the hostname reported by <b><a href="/docs/linux/man/1-hostname/">hostname</a>(1)</b>.  </dd>
</dl> <h3>Miscellaneous options</h3>
<p><b>-x,--auto-quit</b> Automatically exit after a player has won.</p>
<dl> 
<dt><b>-k,--empty-timeout</b><i> secs</i></dt> 
<dd>Automatically stop the server if no one has connected after <i>secs</i> seconds.</dd> 
<dt><b>-t,--tournament</b><i> mins</i></dt> 
<dd>Tournament mode: add AI players after <i>mins</i> minutes.</dd> 
<dt><b>-a,--admin-port</b><i> port</i></dt> 
<dd>Listen for administrative commands on port <i>port</i>.</dd> 
<dt><b>-s,--admin-wait</b></dt> 
<dd>Don't start the game immediately; wait for a command on the admin port (<b>-a</b>) instead.</dd> 
<dt><b>--fixed-seating-order</b></dt> 
<dd>Give players numbers according to the order they enter the game.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debug messages.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The default settings of the server can be influenced with the following three environment variables:</p>
<dl> 
<dt><b>PIONEERS_METASERVER</b></dt> 
<dd>The hostname of the metaserver when no metaserver is specified on the command-line.</dd> 
<dt><b>PIONEERS_SERVER_NAME</b></dt> 
<dd>The hostname of the server. If it is not set, the hostname is determined by <b><a href="/docs/linux/man/1-hostname/">hostname</a>(1)</b>.</dd> 
<dt><b>PIONEERS_DIR</b></dt> 
<dd>The path to the game definition files. If it is not set, the default installation path will be used.  </dd>
</dl> <h2>FILES</h2>
<p><b>/usr/share/games/pioneers/*.game</b> and <b>$XDG_DATA_HOME/pioneers/*.game</b></p>
<p>Game definitions</p><p><b>/usr/share/games/pioneers/computer_names</b></p><p>A list of names the computer player can use</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Steve Langasek &lt;vorlon@debian.org&gt;, and updated by Roland Clobus &lt;rclobus@rclobus.nl&gt;. Pioneers was written by Dave Cole &lt;dave@dccs.com.au&gt;, Andy Heroff &lt;aheroff@mediaone.net&gt;, and Roman Hodek &lt;roman@hodek.net&gt;, with contributions from many other developers on the Internet; see the AUTHORS file in the pioneers distribution for a complete list of contributing authors.</p>
 <h2>SEE ALSO</h2>
<p><b>pioneers(6)</b>, <b>pioneers-server-gtk(6)</b>, <b>pioneersai(6)</b>, <b><a href="/docs/linux/man/1-hostname/">hostname</a>(1)</b></p>
