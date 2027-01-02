---
title: "mfsmaster(8)"
name: "mfsmaster"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfsmaster/"
description: "mfsmaster – start, restart or stop MooseFS master process"
---

<p>mfsmaster – start, restart or stop MooseFS master process</p> <h2>SYNOPSIS</h2>
<p>mfsmaster [-c CFGFILE] [-f] [-d] [-u] [-n] [-i] [-a] [-e] [-x[x]] [-t LOCKTIMEOUT] [ACTION]</p><p>mfsmaster -v</p><p>mfsmaster -h</p><h2>DESCRIPTION</h2>
<p><b>mfsmaster</b> is the master program of MooseFS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>print version information and exit</dd> 
<dt><b>-h</b></dt> 
<dd>print usage information and exit</dd> 
<dt><b>-c</b> <i>CFGFILE</i></dt> 
<dd>specify alternative path of configuration file (default is <b>mfsmaster.cfg</b> in system configuration directory)</dd> 
<dt><b>-f</b></dt> 
<dd>run in foreground, don't daemonize</dd> 
<dt><b>-d</b></dt> 
<dd>run with dangerous options (names: DANGEROUS_*)</dd> 
<dt><b>-u</b></dt> 
<dd>log undefined configuration values (when default is assumed)</dd> 
<dt><b>-n</b></dt> 
<dd>do not attempt to increase limit of core dump size</dd> 
<dt><b>-i</b></dt> 
<dd>ignore some metadata structure errors</dd> 
<dt><b>-a</b></dt> 
<dd>automatically restore metadata from change logs</dd> 
<dt><b>-e</b></dt> 
<dd>(pro only) start without metadata (used to start additional masters)</dd> 
<dt><b>-x</b></dt> 
<dd>produce more verbose output</dd> 
<dt><b>-xx</b></dt> 
<dd>even more verbose output</dd> 
<dt><b>-t</b> <i>LOCKTIMEOUT</i></dt> 
<dd>how long to wait for lockfile (in seconds; default is 1800 seconds)</dd> 
<dt><i>ACTION</i></dt> 
<dd>tells master to perform one of the following actions:</dd>
</dl> <dl> 
<dt>start</dt> 
<dd>Start master process if the process is not already running, otherwise display error message.</dd> 
<dt>stop</dt> 
<dd>Stop master process if the process is running, otherwise display error message.</dd> 
<dt>restart</dt> 
<dd>(default action) If the master process is running, restart it, if it's not running, start it.</dd> 
<dt>reload</dt> 
<dd>Send a signal to master process to reload config files.</dd> 
<dt>info</dt> 
<dd>Send a signal to master process to dump debug information file in working directory.</dd> 
<dt>test</dt> 
<dd>Displays &quot;mfsmaster pid: PID&quot; if the master is running (and return 0) or &quot;mfsmaster is not running&quot; otherwise (and return 1).</dd> 
<dt>kill</dt> 
<dd>Send termination signal to master process.</dd> 
<dt>restore</dt> 
<dd>Restore current metadata file using backup metadata and changelog files (if possible, i.e. if correct files exist), write it to working directory and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>mfsmaster.cfg</b></dt> 
<dd>configuration file for MooseFS master process; refer to <b>mfsmaster.cfg</b>(5) manual for details</dd> 
<dt><b>mfsexports.cfg</b></dt> 
<dd>MooseFS access control file; refer to <b>mfsexports.cfg</b>(5) manual for details</dd> 
<dt><b>mfstopology.cfg</b></dt> 
<dd>Network topology definitions; refer to <b>mfstopology.cfg</b>(5) manual for details</dd> 
<dt><b>mfsipmap.cfg</b></dt> 
<dd>Chunkservers IP mapping definitions; refer to <b>mfsipmap.cfg</b>(5) manual for details</dd> 
<dt><b>.mfsmaster.lock</b></dt> 
<dd>lock file of running MooseFS master process (created in data directory)</dd> 
<dt><b>.bgwriter.lock</b></dt> 
<dd>lock file of running MooseFS master subprocess for storing metadata (created in data directory)</dd> 
<dt><b>metadata.mfs</b>, <b>metadata.mfs.back</b></dt> 
<dd>MooseFS filesystem metadata image (created in data directory)</dd> 
<dt><b>metadata.crc</b></dt> 
<dd>CRC of <b>metadata.mfs</b> file (created in data directory)</dd> 
<dt><b>metadata.mfs.empty</b></dt> 
<dd>An empty metadata file, to be used when starting up a fresh MooseFS instance (created in data directory)</dd> 
<dt><b>changelog.</b>*<b>.mfs</b></dt> 
<dd>MooseFS filesystem metadata change logs (created in data directory)</dd> 
<dt><b>stats.mfs</b></dt> 
<dd>master charts stats (created in data directory)</dd> 
<dt><b>.mfsmaster_info.txt</b></dt> 
<dd>master info file, created by sending the process INFO signal, with work parameters that can be used for debugging/support purposes (created in data directory)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfschunkserver</b>(8), <b>mfsmount</b>(8), <b>mfsmaster.cfg</b>(5), <b>mfsexports.cfg</b>(5), <b>mfstopology.cfg</b>(5)</p>
