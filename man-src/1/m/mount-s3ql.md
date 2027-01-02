---
title: "mount.s3ql(1)"
name: "mount-s3ql"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mount-s3ql/"
description: "mount.s3ql – Mount an S3QL file system"
---

<p>mount.s3ql – Mount an S3QL file system</p> <h2>SYNOPSIS</h2>
<pre><code>mount.s3ql [options] &lt;storage url&gt; &lt;mount point&gt;</code></pre><h2>DESCRIPTION</h2>
<p>S3QL is a file system for online data storage. Before using S3QL, make sure to consult the full documentation (rather than just the man pages which only briefly document the available userspace commands).</p>
<p>The <b>mount.s3ql</b> command mounts the S3QL file system stored in <i>storage</i> <i>url</i> in the directory <i>mount point</i>. The format of the storage url depends on the backend that is used. The S3QL User's Guide should be consulted for a description of the available backends.</p> <h2>OPTIONS</h2>
<p>The <b>mount.s3ql</b> command accepts the following options.</p> <dl> 
<dt><b>--log</b><i> &lt;target&gt;</i></dt> 
<dd>Destination for log messages. Specify <b>none</b> for standard output or <b>syslog</b> for the system logging daemon. Anything else will be interpreted as a file name. Log files will be rotated when they reach 1 MiB, and at most 5 old log files will be kept. Default: <b>~/.s3ql/mount.log</b></dd> 
<dt><b>--cachedir</b><i> &lt;path&gt;</i></dt> 
<dd>Store cached data in this directory (default: <b>~/.s3ql)</b></dd> 
<dt><b>--debug-modules</b><i> &lt;modules&gt;</i></dt> 
<dd>Activate debugging output from specified modules (use commas to separate multiple modules, 'all' for everything). Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--debug</b></dt> 
<dd>Activate debugging output from all S3QL modules. Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--quiet</b></dt> 
<dd>be really quiet</dd> 
<dt><b>--backend-options</b><i> &lt;options&gt;</i></dt> 
<dd>Backend specific options (separate by commas). See backend documentation for available options.</dd> 
<dt><b>--version</b></dt> 
<dd>just print program version and exit</dd> 
<dt><b>--authfile</b><i> &lt;path&gt;</i></dt> 
<dd>Read authentication credentials from this file (default: <b>~/.s3ql/authinfo2)</b></dd> 
<dt><b>--compress</b><i> &lt;algorithm-lvl&gt;</i></dt> 
<dd>Compression algorithm and compression level to use when storing new data. <i>algorithm</i> may be any of <b>lzma</b>, <b>bzip2</b>, <b>zlib</b>, or none. <i>lvl</i> may be any integer from 0 (fastest) to 9 (slowest). Default: <b>lzma-6</b></dd> 
<dt><b>--cachesize</b><i> &lt;size&gt;</i></dt> 
<dd>Cache size in KiB (default: autodetect).</dd> 
<dt><b>--max-cache-entries</b><i> &lt;num&gt;</i></dt> 
<dd>Maximum number of entries in cache (default: autodetect). Each cache entry requires one file descriptor, so if you increase this number you have to make sure that your process file descriptor limit (as set with <b>ulimit -n</b>) is high enough (at least the number of cache entries + 100).</dd> 
<dt><b>--keep-cache</b></dt> 
<dd>Do not purge locally cached files on exit.</dd> 
<dt><b>--allow-other</b></dt> 
<dd>Normally, only the user who called <b>mount.s3ql</b> can access the mount point. This user then also has full access to it, independent of individual file permissions. If the <b>--allow-other</b> option is specified, other users can access the mount point as well and individual file permissions are taken into account for all users.</dd> 
<dt><b>--allow-root</b></dt> 
<dd>Like <b>--allow-other</b>, but restrict access to the mounting user and the root user.</dd> 
<dt><b>--dirty-block-upload-delay</b><i> &lt;seconds&gt;</i></dt> 
<dd>Upload delay for dirty blocks in seconds (default: 10 seconds).</dd> 
<dt><b>--fg</b></dt> 
<dd>Do not daemonize, stay in foreground</dd> 
<dt><b>--fs-name</b><i> FS_NAME</i></dt> 
<dd>Mount name passed to fuse, the name will be shown in the first column of the system mount command output. If not specified your storage url is used.</dd> 
<dt><b>--systemd</b></dt> 
<dd>Run as systemd unit. Consider specifying --log none as well to make use of journald.</dd> 
<dt><b>--metadata-backup-interval</b><i> &lt;seconds&gt;</i></dt> 
<dd>Interval between metadata backups. Should the filesystem crash while mounted, modifications made after the most recent metadata backup may be lost. During backups, the filesystem will be unresponsile. Default: 6h</dd> 
<dt><b>--threads</b><i> &lt;no&gt;</i></dt> 
<dd>Number of parallel upload threads to use (default: auto).</dd> 
<dt><b>--nfs</b></dt> 
<dd>Enable some optimizations for exporting the file system over NFS. (default: False)</dd>
</dl>
<h2>EXIT CODES</h2>
<p><b>mount.s3ql</b> may terminate with the following exit codes:</p> <dl> 
<dt><b>0</b></dt> 
<dd>Everything went well.</dd> 
<dt><b>1</b></dt> 
<dd>An unexpected error occurred. This may indicate a bug in the program.</dd> 
<dt><b>2</b></dt> 
<dd>Invalid command line argument or configuration file key.</dd>
</dl><dl> 
<dt><b>3</b></dt> 
<dd>Invalid backend option.</dd> 
<dt><b>10</b></dt> 
<dd>Could not open log file for writing.</dd> 
<dt><b>11</b></dt> 
<dd>No such backend.</dd> 
<dt><b>12</b></dt> 
<dd>Authentication file has insecure permissions.</dd> 
<dt><b>13</b></dt> 
<dd>Unable to parse proxy settings.</dd> 
<dt><b>14</b></dt> 
<dd>Invalid credentials (Authentication failed).</dd> 
<dt><b>15</b></dt> 
<dd>No permission to access backend (Authorization denied).</dd> 
<dt><b>16</b></dt> 
<dd>Invalid storage URL, specified location does not exist in backend.</dd> 
<dt><b>17</b></dt> 
<dd>Wrong file system passphrase.</dd> 
<dt><b>18</b></dt> 
<dd>No S3QL file system found at given storage URL.</dd> 
<dt><b>19</b></dt> 
<dd>Unable to connect to backend, can't resolve hostname.</dd> 
<dt><b>30</b></dt> 
<dd>File system was not unmounted cleanly.</dd> 
<dt><b>31</b></dt> 
<dd>File system appears to be mounted elsewhere.</dd> 
<dt><b>32</b></dt> 
<dd>Unsupported file system revision (too old).</dd> 
<dt><b>33</b></dt> 
<dd>Unsupported file system revision (too new).</dd> 
<dt><b>34</b></dt> 
<dd>Insufficient free nodes, need to run <b>fsck.s3ql</b>.</dd> 
<dt><b>35</b></dt> 
<dd>Attempted to mount read-only, this is not supported.</dd> 
<dt><b>36</b></dt> 
<dd>Mountpoint does not exist.</dd> 
<dt><b>37</b></dt> 
<dd>Not enough available file descriptors.</dd> 
<dt><b>39</b></dt> 
<dd>Unable to bind file system to mountpoint.</dd> 
<dt><b>45</b></dt> 
<dd>Unable to access cache directory.</dd>
</dl><h2>SEE ALSO</h2>
<p>The S3QL homepage is at <i>https://github.com/s3ql/s3ql/</i>.</p>
<p>The full S3QL documentation should also be installed somewhere on your system, common locations are <b>/usr/share/doc/s3ql</b> or <b>/usr/local/doc/s3ql</b>.</p> <h2>COPYRIGHT</h2>
<p>© 2008 Nikolaus Rath &lt;Nikolaus@rath.org&gt;</p>
