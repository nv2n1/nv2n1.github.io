---
title: "expire_backups(1)"
name: "expire_backups"
section: "1"
letter: "e"
url: "/docs/linux/man/1-expire_backups/"
description: "expire_backups – Intelligently expire old backups"
---

<p>expire_backups – Intelligently expire old backups</p> <h2>SYNOPSIS</h2>
<pre><code>expire_backups [options] &lt;age&gt; [&lt;age&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>expire_backups</b> command intelligently remove old backups that are no longer needed.</p>
<p>To define what backups you want to keep for how long, you define a number of <i>age ranges</i>. <b>expire_backups</b> ensures that you will have at least one backup in each age range at all times. It will keep exactly as many backups as are required for that and delete any backups that become redundant.</p>
<p>Age ranges are specified by giving a list of range boundaries in terms of backup cycles. Every time you create a new backup, the existing backups age by one cycle.</p>
<p>Example: when <b>expire_backups</b> is called with the age range definition <b>1 3 7 14 31</b>, it will guarantee that you always have the following backups available:</p> <dl> 
<dt>1.</dt> 
<dd>A backup that is 0 to 1 cycles old (i.e, the most recent backup)</dd> 
<dt>2.</dt> 
<dd>A backup that is 1 to 3 cycles old</dd> 
<dt>3.</dt> 
<dd>A backup that is 3 to 7 cycles old</dd> 
<dt>4.</dt> 
<dd>A backup that is 7 to 14 cycles old</dd> 
<dt>5.</dt> 
<dd>A backup that is 14 to 31 cycles old</dd>
</dl><p><b>NOTE:</b></p> <p>If you do backups in fixed intervals, then one cycle will be equivalent to the backup interval. The advantage of specifying the age ranges in terms of backup cycles rather than days or weeks is that it allows you to gracefully handle irregular backup intervals. Imagine that for some reason you do not turn on your computer for one month. Now all your backups are at least a month old, and if you had specified the above backup strategy in terms of absolute ages, they would all be deleted! Specifying age ranges in terms of backup cycles avoids these sort of problems.</p><p><b>expire_backups</b> usage is simple. It requires backups to be stored in directories of the form <b>year-month-day_hour:minute:seconds</b> (<b>YYYY-MM-DD_HH:mm:ss</b>) and works on all backups in the current directory. So for the above backup strategy, the correct invocation would be:</p> 
<pre>expire_backups.py 1 3 7 14 31
</pre>
<p>When storing your backups on an S3QL file system, you probably want to specify the <b>--use-s3qlrm</b> option as well. This tells <b>expire_backups</b> to use the <i>s3qlrm</i> command to delete directories.</p>
<p><b>expire_backups</b> uses a &quot;state file&quot; to keep track which backups are how many cycles old (since this cannot be inferred from the dates contained in the directory names). The standard name for this state file is <b>.expire_backups.dat</b>. If this file gets damaged or deleted, <b>expire_backups</b> no longer knows the ages of the backups and refuses to work. In this case you can use the <b>--reconstruct-state</b> option to try to reconstruct the state from the backup dates. However, the accuracy of this reconstruction depends strongly on how rigorous you have been with making backups (it is only completely correct if the time between subsequent backups has always been exactly the same), so it's generally a good idea not to tamper with the state file.</p> <h2>OPTIONS</h2>
<p>The <b>expire_backups</b> command accepts the following options:</p> <dl> 
<dt><b>--quiet</b></dt> 
<dd>be really quiet</dd> 
<dt><b>--log</b><i> &lt;target&gt;</i></dt> 
<dd>Destination for log messages. Specify <b>none</b> for standard output or <b>syslog</b> for the system logging daemon. Anything else will be interpreted as a file name. Log files will be rotated when they reach 1 MiB, and at most 5 old log files will be kept. Default: <b>None</b></dd> 
<dt><b>--debug-modules</b><i> &lt;modules&gt;</i></dt> 
<dd>Activate debugging output from specified modules (use commas to separate multiple modules, 'all' for everything). Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--debug</b></dt> 
<dd>Activate debugging output from all S3QL modules. Debug messages will be written to the target specified by the <b>--log</b> option.</dd> 
<dt><b>--version</b></dt> 
<dd>just print program version and exit</dd> 
<dt><b>--state</b><i> &lt;file&gt;</i></dt> 
<dd>File to save state information in (default: &quot;.expire_backups.dat&quot;)</dd> 
<dt><b>-n</b></dt> 
<dd>Dry run. Just show which backups would be deleted.</dd> 
<dt><b>-p</b><i> &lt;N&gt;,<b></b></i><b><b> --proportion-delete</b></b><i><b> &lt;N&gt;</b></i></dt> 
<dd>Maximum proportion of backups to delete (between 0 and 1, default: 0.5)</dd> 
<dt><b>--reconstruct-state</b></dt> 
<dd>Try to reconstruct a missing state file from backup dates.</dd> 
<dt><b>--use-s3qlrm</b></dt> 
<dd>Use <b>s3qlrm</b> command to delete backups.</dd>
</dl>
<h2>EXIT CODES</h2>
<p><b>expire_backups</b> may terminate with the following exit codes:</p> <dl> 
<dt><b>0</b></dt> 
<dd>Everything went well.</dd> 
<dt><b>1</b></dt> 
<dd>An unexpected error occurred. This may indicate a bug in the program.</dd> 
<dt><b>2</b></dt> 
<dd>Invalid command line argument or configuration file key.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>expire_backups</b> is shipped as part of S3QL, <i>https://github.com/s3ql/s3ql/</i>.</p> <h2>COPYRIGHT</h2>
<p>© 2008 Nikolaus Rath &lt;Nikolaus@rath.org&gt;</p>
