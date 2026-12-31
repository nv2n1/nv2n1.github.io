---

title: "zvbid(1)"
name: "zvbid"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zvbid/"
description: "zvbid – VBI proxy daemon"
---

<p>zvbid – VBI proxy daemon</p> <h2>SYNOPSIS</h2>
<pre><code>zvbid [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>zvbid</b> is a proxy for VBI devices, i.e. it forwards one or more VBI data streams to one or more connected clients and manages channel change requests.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-dev</b> path</dt> 
<dd>Path of a device from which to read data. This argument can be given several times with different devices.</dd> 
<dt><b>-buffers</b> count</dt> 
<dd>Number of buffers to allocate for capturing VBI raw data from devices which support streaming (currently only video4linux, rev. 2) A higher number of buffers can prevent data loss in case of high latency. The downside is higher memory consumption (typically 65kB per buffer.) Default count is 8, maximum is 32.</dd> 
<dt><b>-nodetach</b></dt> 
<dd>Daemon process remains connected to the terminal from which it was started (e.g. so that you can stop it by pressing Control-C keys). Intended for trouble shooting only.</dd> 
<dt><b>-kill</b></dt> 
<dd>Terminates a proxy daemon running for the given device.</dd> 
<dt><b>-debug</b> level</dt> 
<dd>Enables debug output: 0= off(default); 1= general messages; In addition 2, 4, 8, ... can be added to enable debug output for various categories.</dd> 
<dt><b>-syslog</b> level</dt> 
<dd>Enables syslog output.</dd> 
<dt><b>-loglevel</b> level</dt> 
<dd>Log file level</dd> 
<dt><b>-logfile</b> path</dt> 
<dd>Path to the log file.</dd> 
<dt><b>-maxclients</b> count</dt> 
<dd>Max. number of clients which are allowed to connect simultaneously.</dd> 
<dt><b>-help</b></dt> 
<dd>Print a short description of all command line options.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-zvbi-chains/">zvbi-chains</a>(1), <a href="/docs/linux/man/8-v4l-conf/">v4l-conf</a>(8) <br/> http://zapping.sourceforge.net/ (homepage)</p> <h2>AUTHOR</h2>
<p>Tom Zoerner (tomzo AT users.sourceforge.net)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003,2004 Tom Zoerner</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
