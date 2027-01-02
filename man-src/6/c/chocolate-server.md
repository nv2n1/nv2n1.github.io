---
title: "chocolate-server(6)"
name: "chocolate-server"
section: "6"
letter: "c"
url: "/docs/linux/man/6-chocolate-server/"
description: "chocolate-server – dedicated server for chocolate-doom"
---

<p>chocolate-server – dedicated server for chocolate-doom</p> <h2>SYNOPSIS</h2>
<pre><code>chocolate-server [options]</code></pre><h2>DESCRIPTION</h2>
<p>Chocolate Doom is a modern Doom engine designed to behave as similarly to the original Doom game as is possible.</p>
<p><i>chocolate-server</i> is a dedicated server for Chocolate. It is equivalent to running <b>chocolate-doom</b>(6) with the <b>-dedicated</b> option.</p>
<p>Game options are not specified to the server, which merely acts to retransmit data between players in the game; parameters for the game should be specified by the first player to connect to the server, who is designated the controlling player.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ignoreversion</b></dt> 
<dd>Ignore version mismatches between the server and the client. Using this option may cause game desyncs to occur, or differences in protocol may mean the netgame will simply not function at all.</dd> 
<dt><b>-port </b><i>n</i></dt> 
<dd>Use UDP port <i>n</i> for communications instead of the default (2342).</dd> 
<dt><b>-privateserver</b></dt> 
<dd>Don't register with the global master server.</dd> 
<dt><b>-servername </b><i>name</i></dt> 
<dd>Specify a name for the server.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>chocolate-doom</b>(6), <b>chocolate-setup</b>(6)</p> <h2>AUTHOR</h2>
<p>Chocolate Doom is written and maintained by Simon Howard.</p>
<p>This manual was written by Jonathan Dowland.</p> <h2>COPYRIGHT</h2>
<p>Copyright © id Software Inc. Copyright © 2005-8 Simon Howard.</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
