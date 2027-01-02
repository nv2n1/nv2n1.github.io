---
title: "s3qlctrl(1)"
name: "s3qlctrl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3qlctrl/"
description: "s3qlctrl – Control a mounted S3QL file system"
---

<p>s3qlctrl – Control a mounted S3QL file system</p> <h2>SYNOPSIS</h2>
<pre><code>s3qlctrl [options] &lt;action&gt; &lt;mountpoint&gt; ...</code></pre><p>where action may be either of flushcache, dropcache, log, cachesize or backup-metadata.</p><h2>DESCRIPTION</h2>
<p>S3QL is a file system for online data storage. Before using S3QL, make sure to consult the full documentation (rather than just the man pages which only briefly document the available userspace commands).</p>
<p>The <b>s3qlctrl</b> command performs various actions on the S3QL file system mounted in <b>mountpoint</b>.</p>
<p><b>s3qlctrl</b> can only be called by the user that mounted the file system and (if the file system was mounted with <b>--allow-other</b> or <b>--allow-root</b>) the root user.</p>
<p>The following actions may be specified:</p> <dl> 
<dt><b>flushcache</b></dt> 
<dd>Write all modified blocks to the backend. The command blocks until the cache is clean.</dd> 
<dt><b>dropcache</b></dt> 
<dd>Flush the filesystem cache and then drop all contents (i.e., make the cache empty).</dd> 
<dt><b>log</b></dt> 
<dd>Change the amount of information that is logged. The complete syntax is:</dd>
</dl> 
<pre>s3qlctrl [options] log &lt;mountpoint&gt; &lt;level&gt; [&lt;module&gt; ...]
</pre>
<p>here <b>level</b> is the desired new log level and may be either of <i>debug</i>, <i>info</i> or <i>warn</i>. One or more <b>module</b> may only be specified with the <i>debug</i> level and allow to restrict the debug output to just the listed modules.</p>
<dl> 
<dt><b>cachesize</b></dt> 
<dd>Changes the cache size of the file system. This action requires an additional argument that specifies the new cache size in KiB, so the complete command line is:</dd>
</dl> 
<pre>s3qlctrl [options] cachesize &lt;mountpoint&gt; &lt;new-cache-size&gt;
</pre>
<dl> 
<dt><b>backup-metadata</b></dt> 
<dd>Trigger a metadata backup.</dd>
</dl>
<h2>OPTIONS</h2>
<p>The <b>s3qlctrl</b> command also accepts the following options, no matter what specific action is being invoked:</p> <dl> 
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
<p>Hint: run <b>s3qlctrl &lt;action&gt; --help</b> to get help on the additional arguments that the different actions take.</p> <h2>EXIT CODES</h2>
<p><b>s3qlctrl</b> may terminate with the following exit codes:</p> <dl> 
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
