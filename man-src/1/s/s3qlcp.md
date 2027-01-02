---
title: "s3qlcp(1)"
name: "s3qlcp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3qlcp/"
description: "s3qlcp – Copy-on-write replication on S3QL file systems"
---

<p>s3qlcp – Copy-on-write replication on S3QL file systems</p> <h2>SYNOPSIS</h2>
<pre><code>s3qlcp [options] &lt;source-dir&gt; &lt;dest-dir&gt;</code></pre><h2>DESCRIPTION</h2>
<p>S3QL is a file system for online data storage. Before using S3QL, make sure to consult the full documentation (rather than just the man pages which only briefly document the available userspace commands).</p>
<p>The <b>s3qlcp</b> command duplicates the directory tree <b>source-dir</b> into <b>dest-dir</b> without physically copying the file contents. Both source and destination must lie inside the same S3QL file system.</p>
<p>The replication will not take any additional space for the file contents. Metadata usage will increase proportional to the amount of directory entries and inodes. Only if one of directories is modified later on, the modified data will take additional storage space.</p>
<p><b>s3qlcp</b> can only be called by the user that mounted the file system and (if the file system was mounted with <b>--allow-other</b> or <b>--allow-root</b>) the root user.</p>
<p>After the replication, both source and target directory will still be completely ordinary directories. You can regard <b>&lt;src&gt;</b> as a snapshot of <b>&lt;target&gt;</b> or vice versa. However, the most common usage of <b>s3qlcp</b> is to regularly duplicate the same source directory, say <b>documents</b>, to different target directories. For a e.g. monthly replication, the target directories would typically be named something like <b>documents_January</b> for the replication in January, <b>documents_February</b> for the replication in February etc. In this case it is clear that the target directories should be regarded as snapshots of the source directory.</p>
<p>Exactly the same effect could be achieved by an ordinary copy program like <b>cp</b> <b>-a</b>. However, this procedure would be orders of magnitude slower, because <b>cp</b> would have to read every file completely (so that S3QL had to fetch all the data over the network from the backend) before writing them into the destination folder (at which point S3QL would de-duplicate the data).</p> <h3>Snapshotting vs Hardlinking</h3>
<p>Snapshot support in S3QL is inspired by the hardlinking feature that is offered by programs like <i>rsync</i> or <i>storeBackup</i>. These programs can create a hardlink instead of copying a file if an identical file already exists in the backup. However, using hardlinks has disadvantages:</p> <ul> <li>backups and restores always have to be made with a special program that takes care of the hardlinking. The backups must not be touched by any other programs (they may make changes that inadvertently affect other hardlinked files)</li> <li>special care needs to be taken to handle files which are already hardlinked (the restore program needs to know that the hardlink was not introduced by the backup program)</li>
</ul><p>S3QL snapshots do not have these problems, and they can be used with any backup program.</p> <h2>OPTIONS</h2>
<p>The <b>s3qlcp</b> command accepts the following options:</p> <dl> 
<dt><b>--log</b><i> &lt;target&gt;</i></dt> 
<dd>Destination for log messages. Specify <b>none</b> for standard output or <b>syslog</b> for the system logging daemon. Anything else will be interpreted as a file name. Log files will be rotated when they reach 1 MiB, and at most 5 old log files will be kept. Default: <b>None</b></dd> 
<dt><b>--debug-modules</b><i> &lt;modules&gt;</i></dt> 
<dd>Activate debugging output from specified modules (use commas to separate multiple modules, 'all' for everything). Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--debug</b></dt> 
<dd>Activate debugging output from all S3QL modules. Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--quiet</b></dt> 
<dd>be really quiet</dd> 
<dt><b>--version</b></dt> 
<dd>just print program version and exit</dd>
</dl>
<h2>EXIT CODES</h2>
<p><b>s3qlcp</b> may terminate with the following exit codes:</p> <dl> 
<dt><b>0</b></dt> 
<dd>Everything went well.</dd> 
<dt><b>1</b></dt> 
<dd>An unexpected error occurred. This may indicate a bug in the program.</dd> 
<dt><b>2</b></dt> 
<dd>Invalid command line argument or configuration file key.</dd>
</dl><h2>SEE ALSO</h2>
<p>The S3QL homepage is at <i>https://github.com/s3ql/s3ql/</i>.</p>
<p>The full S3QL documentation should also be installed somewhere on your system, common locations are <b>/usr/share/doc/s3ql</b> or <b>/usr/local/doc/s3ql</b>.</p> <h2>COPYRIGHT</h2>
<p>© 2008 Nikolaus Rath &lt;Nikolaus@rath.org&gt;</p>
