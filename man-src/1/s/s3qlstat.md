---
title: "s3qlstat(1)"
name: "s3qlstat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3qlstat/"
description: "s3qlstat – Gather S3QL file system statistics"
---

<p>s3qlstat – Gather S3QL file system statistics</p> <h2>SYNOPSIS</h2>
<pre><code>s3qlstat [options] &lt;mountpoint&gt;</code></pre><h2>DESCRIPTION</h2>
<p>S3QL is a file system for online data storage. Before using S3QL, make sure to consult the full documentation (rather than just the man pages which only briefly document the available userspace commands).</p>
<p>The <b>s3qlstat</b> command prints statistics about the S3QL file system mounted at <b>mountpoint</b>.</p>
<p><b>s3qlstat</b> can only be called by the user that mounted the file system and (if the file system was mounted with <b>--allow-other</b> or <b>--allow-root</b>) the root user.</p> <h2>OPTIONS</h2>
<p>The <b>s3qlstat</b> command accepts the following options:</p> <dl> 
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
<dt><b>--raw</b></dt> 
<dd>Do not pretty-print numbers</dd>
</dl>
<h2>EXIT CODES</h2>
<p><b>s3qlstat</b> may terminate with the following exit codes:</p> <dl> 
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
