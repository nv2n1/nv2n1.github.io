---
title: "mfsgui(8)"
name: "mfsgui"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfsgui/"
description: "mfsgui – start, restart or stop MooseFS GUI server"
---

<p>mfsgui – start, restart or stop MooseFS GUI server</p> <h2>SYNOPSIS</h2>
<p>mfsgui [-c CFGFILE] [-f] [-d] [-u] [-n] [-t LOCKTIMEOUT] [ACTION]</p><p>mfsgui -v</p><p>mfsgui -h</p><h2>DESCRIPTION</h2>
<p><b>mfsgui</b> is the MooseFS GUI server. It consist of a HTTP server and scripts that make up the GUI interface to MooseFS. The user can access the GUI via any web browser, using the IP (or appropriate domain name) and port defined in <b>mfsgui.cfg</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>print version information and exit</dd> 
<dt><b>-h</b></dt> 
<dd>print usage information and exit</dd> 
<dt><b>-c</b> <i>CFGFILE</i></dt> 
<dd>specify alternative path of configuration file (default is <b>mfsgui.cfg</b> in system configuration directory)</dd> 
<dt><b>-f</b></dt> 
<dd>run in foreground, don't daemonize</dd> 
<dt><b>-d</b></dt> 
<dd>run with dangerous options (names: DANGEROUS_*)</dd> 
<dt><b>-u</b></dt> 
<dd>log undefined configuration values (when default is assumed)</dd> 
<dt><b>-n</b></dt> 
<dd>do not attempt to increase limit of core dump size</dd> 
<dt><b>-t</b> <i>LOCKTIMEOUT</i></dt> 
<dd>how long to wait for lockfile (in seconds; default is 60 seconds)</dd> 
<dt><i>ACTION</i></dt> 
<dd>tells MooseFS GUI server to perform one of the following actions:</dd>
</dl> <dl> 
<dt>start</dt> 
<dd>Start MooseFS GUI server process if the process is not already running, otherwise display error message.</dd> 
<dt>stop</dt> 
<dd>Stop MooseFS GUI server process if the process is running, otherwise display error message.</dd> 
<dt>restart</dt> 
<dd>(default action) If the MooseFS GUI server process is running, restart it, if it's not running, start it.</dd> 
<dt>reload</dt> 
<dd>Send a signal to MooseFS GUI server process to reload config files.</dd> 
<dt>info</dt> 
<dd>Send a signal to MooseFS GUI server process to dump debug information file in working directory.</dd> 
<dt>test</dt> 
<dd>Displays &quot;mfsgui pid: PID&quot; if the MooseFS GUI server is running (and return 0) or &quot;mfsgui is not running&quot; otherwise (and return 1).</dd> 
<dt>kill</dt> 
<dd>Send termination signal to MooseFS GUI server process.</dd> 
<dt>restore</dt> 
<dd>Not implemented.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>mfsgui.cfg</b></dt> 
<dd>configuration file for MooseFS GUI server process; refer to <b>mfsgui.cfg</b>(5) manual for details</dd> 
<dt><b>.mfsgui.lock</b></dt> 
<dd>lock file of running MooseFS GUI server process (created in data directory)</dd> 
<dt><i>scripts</i></dt> 
<dd>various python, javascript, and other (static) files used to serve the GUI interface via HTTP; these files are installed in whatever directory is the default at installation time for <b>ROOT_DIR</b> in <b>mfsgui.cfg</b></dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8), <b>mfsgui.cfg</b>(5)</p>
