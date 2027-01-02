---
title: "mfschunkserver(8)"
name: "mfschunkserver"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfschunkserver/"
description: "mfschunkserver – start, restart or stop MooseFS chunkserver process"
---

<p>mfschunkserver – start, restart or stop MooseFS chunkserver process</p> <h2>SYNOPSIS</h2>
<p>mfschunkserver [-c CFGFILE] [-f] [-d] [-u] [-n] [-t LOCKTIMEOUT] [ACTION]</p><p>mfschunkserver -v</p><p>mfschunkserver -h</p><h2>DESCRIPTION</h2>
<p><b>mfschunkserver</b> is the data server of MooseFS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>print version information and exit</dd> 
<dt><b>-h</b></dt> 
<dd>print usage information and exit</dd> 
<dt><b>-c</b> <i>CFGFILE</i></dt> 
<dd>specify alternative path of configuration file (default is <b>mfschunkserver.cfg</b> in system configuration directory)</dd> 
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
<dd>tells chunkserver to perform one of the following actions:</dd>
</dl> <dl> 
<dt>start</dt> 
<dd>Start chunkserver process if the process is not already running, otherwise display error message.</dd> 
<dt>stop</dt> 
<dd>Stop chunkserver process if the process is running, otherwise display error message.</dd> 
<dt>restart</dt> 
<dd>(default action) If the chunkserver process is running, restart it, if it's not running, start it.</dd> 
<dt>reload</dt> 
<dd>Send a signal to chunkserver process to reload config files.</dd> 
<dt>info</dt> 
<dd>Send a signal to chunkserver process to dump debug information file in working directory.</dd> 
<dt>test</dt> 
<dd>Displays &quot;mfschunkserver pid: PID&quot; if the chunkserver is running (and return 0) or &quot;mfschunkserver is not running&quot; otherwise (and return 1).</dd> 
<dt>kill</dt> 
<dd>Send termination signal to chunkserver process.</dd> 
<dt>restore</dt> 
<dd>Not implemented.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>mfschunkserver.cfg</b></dt> 
<dd>configuration file for MooseFS chunkserver process; refer to <b>mfschunkserver.cfg</b>(5) manual for details</dd> 
<dt><b>mfshdd.cfg</b></dt> 
<dd>list of directories (mountpoints) used for MooseFS storage; refer to <b>mfshdd.cfg</b>(5) manual for details</dd> 
<dt><b>.mfschunkserver.lock</b></dt> 
<dd>lock file of running MooseFS chunkserver process (created in data directory)</dd> 
<dt><b>chunkserverid.mfs</b></dt> 
<dd>chunkserver ID, assigned by MooseFS master during first connection (created in data directory)</dd> 
<dt><b>csstats.mfs</b></dt> 
<dd>chunkserver charts stats (created in data directory)</dd> 
<dt><b>.mfschunkserver_info.txt</b></dt> 
<dd>chunkserver info file, created by sending the process INFO signal, with work parameters that can be used for debugging/support purposes (created in data directory)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8), <b>mfsmount</b>(8), <b>mfschunkserver.cfg</b>(5), <b>mfshdd.cfg</b>(5)</p>
