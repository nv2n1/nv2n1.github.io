---
title: "pioneersai(6)"
name: "pioneersai"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pioneersai/"
description: "pioneersai – Computer player for Pioneers"
---

<p>pioneersai – Computer player for Pioneers</p>
 <h2>SYNOPSIS</h2>
<pre><code>pioneersai [ -s server ] [ -p port ] -n name [ -a algorithm ] [ -t milliseconds ] [ -c ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pioneersai</b> command.</p>
<p><b>Pioneers</b> is an emulation of the Settlers of Catan board game which can be played over the internet. This is a computer player implementation that can take part in Pioneers games.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s,--server</b><i> server</i></dt> 
<dd>Connect to a pioneers game running on <i>server</i>.</dd> 
<dt><b>-p,--port</b><i> port</i></dt> 
<dd>Connect to a pioneers game running on <i>port</i>.</dd> 
<dt><b>-n,--name</b><i> name</i></dt> 
<dd>Specify <i>name</i> of the computer player.</dd> 
<dt><b>-a,--algorithm</b><i> algorithm</i></dt> 
<dd>Specify <i>algorithm</i> of the computer player. The algorithms for active partipants in a game are &quot;greedy&quot; and &quot;genetic&quot;. The default algorithm is &quot;greedy&quot;. Other allowed values are: lobbybot, logbot.</dd> 
<dt><b>--chromosome-file</b><i> filename</i></dt> 
<dd>The filename for the file that contains the chromosome for the &quot;genetic&quot; algorithm. When not specified, the default chromosome is used.</dd> 
<dt><b>-t,--time</b><i> milliseconds</i></dt> 
<dd>Time to wait between turns, in <i>milliseconds</i>. Default is 1000.</dd> 
<dt><b>-c,--chat-free</b></dt> 
<dd>Do not chat with other players.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debug messages.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Jeff Breidenbach &lt;jab@debian.org&gt;, and updated by Roland Clobus &lt;rclobus@rclobus.nl&gt;. Pioneers was written by Dave Cole &lt;dave@dccs.com.au&gt;, Andy Heroff &lt;aheroff@mediaone.net&gt;, and Roman Hodek &lt;roman@hodek.net&gt;, with contributions from many other developers on the Internet; see the AUTHORS file in the pioneers distribution for a complete list of contributing authors.</p>
 <h2>SEE ALSO</h2>
<p><b>pioneers(6)</b>, <b>pioneers-server-gtk(6)</b>, <b>pioneers-server-console(6)</b></p>
