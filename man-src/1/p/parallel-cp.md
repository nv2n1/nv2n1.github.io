---
title: "parallel-cp(1)"
name: "parallel-cp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parallel-cp/"
description: "pcp – Recursive, parallel copy of directory trees"
---

<p>pcp – Recursive, parallel copy of directory trees</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [options] &lt;source&gt; [&lt;source&gt; ...] &lt;destination&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pcp</b> command is a is a wrapper that starts several <b>sync</b> processes to copy directory trees in parallel. This is allows much better copying performance on file system that have relatively high latency when retrieving individual files like S3QL.</p>
<p><b>Note</b>: Using this program only improves performance when copying <i>from</i> an S3QL file system. When copying <i>to</i> an S3QL file system, using <b>pcp</b> is more likely to <i>decrease</i> performance.</p> <h2>OPTIONS</h2>
<p>The <b>pcp</b> command accepts the following options:</p> <dl> 
<dt><b>--log</b><i> &lt;target&gt;</i></dt> 
<dd>Destination for log messages. Specify <b>none</b> for standard output or <b>syslog</b> for the system logging daemon. Anything else will be interpreted as a file name. Log files will be rotated when they reach 1 MiB, and at most 5 old log files will be kept. Default: <b>None</b></dd> 
<dt><b>--quiet</b></dt> 
<dd>be really quiet</dd> 
<dt><b>--debug-modules</b><i> &lt;modules&gt;</i></dt> 
<dd>Activate debugging output from specified modules (use commas to separate multiple modules, 'all' for everything). Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--debug</b></dt> 
<dd>Activate debugging output from all S3QL modules. Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--version</b></dt> 
<dd>just print program version and exit</dd> 
<dt><b>-a</b></dt> 
<dd>Pass -aHAX option to rsync.</dd> 
<dt><b>--processes</b><i> &lt;no&gt;</i></dt> 
<dd>Number of rsync processes to use (default: 10).</dd>
</dl>
<h2>EXIT CODES</h2>
<p><b>pcp</b> may terminate with the following exit codes:</p> <dl> 
<dt><b>0</b></dt> 
<dd>Everything went well.</dd> 
<dt><b>1</b></dt> 
<dd>An unexpected error occurred. This may indicate a bug in the program.</dd> 
<dt><b>2</b></dt> 
<dd>Invalid command line argument or configuration file key.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>pcp</b> is shipped as part of S3QL, <i>https://github.com/s3ql/s3ql/</i>.</p> <h2>COPYRIGHT</h2>
<p>© 2008 Nikolaus Rath &lt;Nikolaus@rath.org&gt;</p>
