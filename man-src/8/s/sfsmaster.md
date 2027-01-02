---
title: "sfsmaster(8)"
name: "sfsmaster"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sfsmaster/"
description: "sfsmaster – start, restart or stop Sauna File System metadata server process"
---

<p>sfsmaster – start, restart or stop Sauna File System metadata server process</p> <h2>SYNOPSIS</h2>
<pre><code>sfsmaster [-c CFGFILE] [-u] [-d] [-t LOCKTIMEOUT] [ACTION]
sfsmaster -v
sfsmaster -h</code></pre><h2>DESCRIPTION</h2>
<p><b>sfsmaster</b> is the metadata server program of Sauna File System. Depending on parameters it can start, restart or stop SaunaFS metadata server process. Without any options it starts SaunaFS metadata server, killing previously run process if lock file exists.</p>
<p>Metadata server can work in one of two modes (personalities):</p>

<p>1.master . shadow</p>
<p>If metadata server works with <i>master</i> personality it acts as main metadata server govering all file system metadata modifications. If metadata server works with <i>shadow</i> personality it acts as backup metadata server ready for immediate deployment as new <i>master</i> in case of current <i>master</i> failure. Shadow only accepts connections from saunafs-admin, i.e. sfschunkserver, sfsmetalogger and sfsmount (the client) are not allowed to connect to <i>shadow</i> instance.</p>
<p>Current metadata server personality is defined in metadata server configuration file and can be changed on the fly from <i>shadow</i> to <i>master</i> by proper modification and reloading of its configuration file.</p>
<p><i>Master</i> and <i>shadow</i> are designed to run simultaneously in sync forever. It is very unlikely but still (due to a memory corruption or a bug) possible that after some time their metadata will somehow differ. Since version 2.5.2 metadata checksum is maintained both by <i>master</i> and <i>shadow</i>, in order to detect and fix possible metadata corruptions. In case mismatch is detected <i>shadow</i> asks <i>master</i> to double check its metadata and dump its current snapshot. After the metadata is dumped and the checksum in <i>master</i> is recalculated shadow downloads the new metadata snapshot, which should ensure that master and all shadows have exactly the same metadata.</p>
<p>SIGHUP (or <i>reload</i> <i>ACTION</i>) forces <b>sfsmaster</b> to reload all configuration files.</p>
<p><b>-v</b></p>
<p>print version information and exit</p>
<p><b>-h</b></p>
<p>print usage information and exit</p>
<p><b>-c</b> <i>CFGFILE</i></p>
<p>specify alternative path of configuration file (default is <b>sfsmaster.cfg</b> in system configuration directory)</p>
<p><b>-u</b></p>
<p>log undefined configuration values (when default is assumed)</p>
<p><b>-d</b></p>
<p>run in foreground, don’t daemonize</p>
<p><b>-t</b> <i>LOCKTIMEOUT</i></p>
<p>how long to wait for lockfile (default is 60 seconds)</p>
<p><i>ACTION</i></p>
<p>is the one of <b>start</b>, <b>stop</b>, <b>restart</b>, <b>reload</b>, <b>test</b>, <b>isalive</b> or <b>kill</b>. Default action is <b>restart</b>.</p> <h2>FILES</h2>
<p><b>sfsmaster.cfg</b></p>
<p>configuration file for SaunaFS master process (see <b>sfsmaster.cfg</b>(5) manual)</p>
<p><b>sfsexports.cfg</b></p>
<p>SaunaFS access control file (used with <b>sfsmount</b>s 1.6.0 or later, see <b>sfsexports.cfg</b>(5) manual)</p>
<p><b>sfstopology.cfg</b></p>
<p>Network topology definitions (see <b>sfstopology.cfg</b>(5) manual)</p>
<p><b>sfsmaster.lock</b></p>
<p>PID file of running SaunaFS master process</p>
<p><b>.sfsmaster.lock</b></p>
<p>lock file of running SaunaFS master process (created in data directory)</p>
<p><b>metadata.sfs</b>, <b>metadata.sfs.back</b></p>
<p>SaunaFS filesystem metadata image</p>
<p><b></b>changelog.*.sfs<b></b></p>
<p>SaunaFS filesystem metadata change logs (merged into <b>metadata.sfs</b> once per hour)</p>
<p><b>data.stats</b></p>
<p>SaunaFS master charts state</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsmetarestore(8), sfschunkserver(8), sfsmount(1), sfsmaster.cfg(5), sfsexports.cfg(5), sfstopology.cfg(5), sfs(7)</p>
