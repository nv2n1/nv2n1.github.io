---
title: "mfssupervisor(8)"
name: "mfssupervisor"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfssupervisor/"
description: "mfssupervisor – tool for controlling the work of MooseFS master process"
---

<p>mfssupervisor – tool for controlling the work of MooseFS master process</p> <h2>SYNOPSIS</h2>
<p>mfssupervisor [-xdfrc] [-l new leader ip] [-s mode] [-B local address] [-H master host name] [-P master supervising port]</p><p>mfssupervisor -v</p><p>mfssupervisor -h</p><h2>DESCRIPTION</h2>
<p><b>mfssupervisor</b> is the supervisor program of MooseFS. It can be used to force certain actions of MooseFS master(s), like saving metadata or changing leadership. When no action (options <b>-r</b>, <b>-l</b> or <b>-s</b>) is defined, the tool will just display info about the master(s) current state(s).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>print version information and exit</dd> 
<dt><b>-h</b></dt> 
<dd>print usage information and exit</dd> 
<dt><b>-x</b></dt> 
<dd>produce more verbose output</dd> 
<dt><b>-d</b></dt> 
<dd>(pro only) dry run (print info, but do not change anything)</dd> 
<dt><b>-f</b></dt> 
<dd>(pro only) force electing not synchronized follower; see NOTES</dd> 
<dt><b>-r</b></dt> 
<dd>(pro only) try to resolve the master states situation; usually selects one of the followers and sets its state to ELECT if no elects or leaders are present</dd> 
<dt><b>-l</b></dt> 
<dd>(pro only) try to change the role of the master with given IP to leader;</dd> 
<dt><b>-c</b></dt> 
<dd>(pro only) run configuration consistency check; if any inconsistencies are present, they will be reported via syslog</dd> 
<dt><b>-s</b></dt> 
<dd>force metadata store or (pro only) metadata check on given master group (pro version requires specifying a mode, possible values: <b>L</b> - LEADER only, <b>F</b> - FOLLOWERS only, <b>A</b> - all servers with CRC check, <b>C</b> - all servers CRC check only, no metadata is stored on disk)</dd> 
<dt><b>-B</b></dt> 
<dd>local address to use for master connections (default: *, i.e. default local address)</dd> 
<dt><b>-H</b></dt> 
<dd>use given host to find your master server(s) (default: mfsmaster)</dd> 
<dt><b>-P</b></dt> 
<dd>use given port to connect to your master server(s) (default: 9419)</dd>
</dl> <h2>NOTES</h2>
<p>Options <b>-s</b>,<b>-r</b> and <b>-l</b> are mutually exclusive</p>
<p>Option <b>-f</b> can be used only with option <b>-r</b></p>
<p>Option <b>-d</b> can be used only with option <b>-r</b> or <b>-l</b></p>
<p>Option <b>-f</b> shouldn't be used unless it is necessary in situations when not all master servers defined in DNS are connected (i.e. after a crash when one of the master machines is offline). In an environment where all master machines are present, the leader should be picked automatically.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8)</p>
