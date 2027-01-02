---
title: "sfschunkserver(8)"
name: "sfschunkserver"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sfschunkserver/"
description: "sfschunkserver – start, restart or stop Sauna File System chunkserver process"
---

<p>sfschunkserver – start, restart or stop Sauna File System chunkserver process</p> <h2>SYNOPSIS</h2>
<pre><code>sfschunkserver [-c CFGFILE] [-u] [-d] [-t LOCKTIMEOUT] [ACTION]
sfschunkserver -v
sfschunkserver -h</code></pre><h2>DESCRIPTION</h2>
<p><b>sfschunkserver</b> is the data server of Sauna File System. Depending on parameters it can start, restart or stop SaunaFS chunkserver process. Without any options it starts SaunaFS chunkserver, killing previously run process if lock file exists.</p>
<p>SIGHUP (or <b>reload</b> <i>ACTION</i>) forces <b>sfschunkserver</b> to reload all configuration files.</p>
<p>Chunkserver periodically tests stored chunks (see <b>HDD_TEST_FREQ</b> option in <b>sfschunkserver.cfg</b> manual).</p>
<p>SaunaFS master doesn’t send metadata change logs to chunkserver and expect at least one <b>sfsmetalogger</b> daemon to connect.</p>
<p>Chunkserver scans attached disks in background.</p> <h2>OPTIONS</h2>
<p><b>-v</b></p>
<p>print version information and exit</p>
<p><b>-h</b></p>
<p>print usage information and exit</p>
<p><b>-c</b> <i>CFGFILE</i></p>
<p>specify alternative path of configuration file (default is <b>sfschunkserver.cfg</b> in system configuration directory)</p>
<p><b>-u</b></p>
<p>log undefined configuration values (when default is assumed)</p>
<p><b>-d</b></p>
<p>run in foreground, don’t daemonize</p>
<p><b>-t</b> <i>LOCKTIMEOUT</i></p>
<p>how long to wait for lockfile (default is 60 seconds)</p>
<p><i>ACTION</i> is the one of <b>start</b>, <b>stop</b>, <b>restart</b>, <b>reload</b>, <b>test</b>, <b>isalive</b> or <b>kill</b>. Default action is <b>restart</b>.</p> <h2>FILES</h2>
<p><b>sfschunkserver.cfg</b></p>
<p>configuration file for SaunaFS chunkserver process; refer to <b>sfschunkserver.cfg</b>(5) manual for details</p>
<p><b>sfshdd.cfg</b></p>
<p>list of directories (mountpoints) used for SaunaFS storage (one per line; directory prefixed by <b>*</b> character causes given directory to be freed by replicating all data already stored there to another locations)</p>
<p><b>sfschunkserver.lock</b></p>
<p>PID file of running SaunaFS chunkserver process</p>
<p><b>.sfschunkserver.lock</b></p>
<p>lock file of running SaunaFS chunkserver process (created in data directory)</p>
<p><b>data.csstats</b></p>
<p>Chunkserver charts state</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsmaster(8), sfsmount(1), sfschunkserver.cfg(5), sfshdd.cfg(5), sfs(7)</p>
