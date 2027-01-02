---
title: "umount.s3ql(1)"
name: "umount-s3ql"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umount-s3ql/"
description: "umount.s3ql – Unmount an S3QL file system"
---

<p>umount.s3ql – Unmount an S3QL file system</p> <h2>SYNOPSIS</h2>
<pre><code>umount.s3ql [options] &lt;mount point&gt;</code></pre><h2>DESCRIPTION</h2>
<p>S3QL is a file system for online data storage. Before using S3QL, make sure to consult the full documentation (rather than just the man pages which only briefly document the available userspace commands).</p>
<p>The <b>umount.s3ql</b> command unmounts the S3QL file system mounted in the directory <i>mount point</i> and blocks until all data has been uploaded to the storage backend.</p>
<p>Only the user who mounted the file system with <b>mount.s3ql</b> is able to unmount it with <b>umount.s3ql</b>. If you are root and want to unmount an S3QL file system mounted by an ordinary user, you have to use the <b>fusermount -u</b> or <b>umount</b> command instead. Note that these commands do not block until all data has been uploaded, so if you use them instead of <b>umount.s3ql</b> then you should manually wait for the <b>mount.s3ql</b> process to terminate before shutting down the system.</p> <h2>OPTIONS</h2>
<p>The <b>umount.s3ql</b> command accepts the following options.</p> <dl> 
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
<dt><b>--lazy<b>,</b><b> -z</b></b></dt> 
<dd>Lazy umount. Detaches the file system immediately, even if there are still open files. The data will be uploaded in the background once all open files have been closed.</dd>
</dl>
<h2>EXIT CODES</h2>
<p><b>umount.s3ql</b> may terminate with the following exit codes:</p> <dl> 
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
