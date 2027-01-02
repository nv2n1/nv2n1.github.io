---
title: "mfsmetalogger(8)"
name: "mfsmetalogger"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfsmetalogger/"
description: "mfsmetalogger – start, restart or stop MooseFS metalogger process"
---

<p>mfsmetalogger – start, restart or stop MooseFS metalogger process</p> <h2>SYNOPSIS</h2>
<p>mfsmetalogger [-c CFGFILE] [-f] [-d] [-u] [-n] [-t LOCKTIMEOUT] [ACTION]</p><p>mfsmetalogger -v</p><p>mfsmetalogger -h</p><h2>DESCRIPTION</h2>
<p><b>mfsmetalogger</b> is the metadata replication server of MooseFS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>print version information and exit</dd> 
<dt><b>-h</b></dt> 
<dd>print usage information and exit</dd> 
<dt><b>-c</b> <i>CFGFILE</i></dt> 
<dd>specify alternative path of configuration file (default is <b>mfsmetalogger.cfg</b> in system configuration directory)</dd> 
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
<dd>tells metalogger to perform one of the following actions:</dd>
</dl> <dl> 
<dt>start</dt> 
<dd>Start metalogger process if the process is not already running, otherwise display error message.</dd> 
<dt>stop</dt> 
<dd>Stop metalogger process if the process is running, otherwise display error message.</dd> 
<dt>restart</dt> 
<dd>(default action) If the metalogger process is running, restart it, if it's not running, start it.</dd> 
<dt>reload</dt> 
<dd>Send a signal to metalogger process to reload config files.</dd> 
<dt>info</dt> 
<dd>Send a signal to metalogger process to dump debug information file in working directory.</dd> 
<dt>test</dt> 
<dd>Displays &quot;mfsmetalogger pid: PID&quot; if the metalogger is running (and return 0) or &quot;mfsmetalogger is not running&quot; otherwise (and return 1).</dd> 
<dt>kill</dt> 
<dd>Send termination signal to metalogger process.</dd> 
<dt>restore</dt> 
<dd>Not implemented.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>mfsmetalogger.cfg</b></dt> 
<dd>configuration file for MooseFS metalogger process; refer to <b>mfsmetalogger.cfg</b>(5) manual for details</dd> 
<dt><b>.mfsmetalogger.lock</b></dt> 
<dd>lock file of running MooseFS metalogger process (created in data directory)</dd> 
<dt><b>changelog_ml.</b>*<b>.mfs</b></dt> 
<dd>MooseFS filesystem metadata change logs (backup of master change log files, created in data directory)</dd> 
<dt><b>metadata.ml.mfs.back</b></dt> 
<dd>Latest copy of complete metadata.mfs.back file from MooseFS master (created in data directory)</dd> 
<dt><b>.mfsmetalogger_info.txt</b></dt> 
<dd>metalogger info file, created by sending the process INFO signal, with work parameters that can be used for debugging/support purposes (created in data directory)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8), <b>mfsmetalogger.cfg</b>(5)</p>
