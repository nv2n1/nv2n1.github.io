---
title: "ricochet(6)"
name: "ricochet"
section: "6"
letter: "r"
url: "/docs/linux/man/6-ricochet/"
description: "ricochet – client application for multi-player ricochet robots game"
---

<p>ricochet – client application for multi-player ricochet robots game</p> <h2>SYNOPSIS</h2>
<pre><code>ricochet --host &lt;hostname&gt; --port &lt;port&gt; --name &lt;username&gt; --game &lt;gamename&gt; --watch</code></pre><h2>DESCRIPTION</h2>
<p><i>Ricochet</i> is a client for the Ricochet Robots server (rrserve). It provides a view of the board and permits the user to fully interact with the server, both managing the set of games running in the server and playing individual games.</p> <h2>USAGE</h2>
<p>Options are as follows:</p>
<dl> 
<dt><b>--help,--usage</b></dt> 
<dd>Print a help/usage message and exit.</dd> 
<dt><b>-h,--host </b><i>hostname</i></dt> 
<dd>Select the host running the Ricochet Robots server. By default, ricochet connects to localhost</dd> 
<dt><b>-p,--port </b><i>port</i></dt> 
<dd>Select the TCP port to connect to. By default, ricochet connects to port 5252.</dd> 
<dt><b>-n,--name </b><i>username</i></dt> 
<dd>Specify the player name to present to the server. This name will be shown to all other players. By default, this is the user's login name.</dd> 
<dt><b>-g,--game gamename</b></dt> 
<dd>Select a game to join or create. By default, ricochet presents a dialog showing the available games and also allowing the user to create a new game.</dd> 
<dt><b>-w,--watch</b></dt> 
<dd>This allows the user to watch the selected game rather than participating in it.</dd>
</dl> <h2>AUTHOR</h2>
<p>icochet is the work of Keith Packard &lt;keithp@keithp.com&gt;</p>
<p>Ricochet is <br/> Copyright 2003,2012 Keith Packard. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA. Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
