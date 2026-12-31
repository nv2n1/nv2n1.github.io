---
title: "jfs_fsck(8)"
name: "jfs_fsck"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jfs_fsck/"
description: "jfs_fsck – initiate replay of the JFS transaction log, and check and repair a JFS formatted device"
---

<p><b>jfs_fsck</b> - initiate replay of the JFS transaction log, and check and repair a JFS formatted device</p>
 <h2>SYNOPSIS</h2>
<pre><code>jfs_fsck [ -afnpvV ] [ -j journal_device ] [ --omit_journal_replay ] [ --replay_journal_only ] device</code></pre><h2>DESCRIPTION</h2>
<p><b>jfs_fsck</b> is used to replay the JFS transaction log, check a JFS formatted device for errors, and fix any errors found.</p>
<p><i>device</i> is the special file name corresponding to the actual device to be checked (e.g.<b> /dev/hdb1</b>).</p>
<p><b>jfs_fsck</b> must be run as root.</p>
 <h2>WARNING</h2>
<p><b>jfs_fsck</b> should only be used to check an <b>unmounted</b> file system or a file system that is mounted READ ONLY. Using <b>jfs_fsck</b> to check a file system mounted other than READ ONLY could seriously damage the file system!</p>
 <h2>OPTIONS</h2>
<p>If no options are selected, the default is <b>-p</b>.</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Autocheck mode - Replay the transaction log. Do not continue fsck processing unless the aggregate state is dirty or the log replay failed. Functionally equivalent to <b>-p</b>. Autocheck mode is typically the default mode used when <b>jfs_fsck</b> is called at boot time.</dd> 
<dt><b>-f</b></dt> 
<dd>Replay the transaction log and force checking even if the file system appears clean. Repair all problems automatically.</dd> 
<dt><b>-j</b><i> journal_device</i></dt> 
<dd>Specify the journal device.</dd> 
<dt><b>-n</b></dt> 
<dd>Open the file system read only. Do not replay the transaction log. Report errors, but do not repair them.</dd> 
<dt><b>--omit_journal_replay</b></dt> 
<dd>Omit the replay of the transaction log. This option should not be used unless as a last resort (i.e. the log has been severely corrupted and replaying it causes further problems).</dd> 
<dt><b>-p</b></dt> 
<dd>Automatically repair (&quot;preen&quot;) the file system. Replay the transaction log. Do not continue fsck processing unless the aggregate state is dirty or the log replay failed. Functionally equivalent to <b>-a</b>.</dd> 
<dt><b>--replay_journal_only</b></dt> 
<dd>Only replay the transaction log. Do not continue with a full file system check if the replay fails or if the file system is still dirty even after a journal replay. In general, this option should only be used for debugging purposes as it could leave the file system in an unmountable state. This option cannot be used with <b>-f</b>, <b>-n</b>, or <b>--omit_journal_replay</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose messaging - print details and debug statements to stdout.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit (regardless of any other chosen options).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Check the 3rd partition on the 2nd hard disk, print extended information to stdout, replay the transaction log, force complete jfs_fsck checking, and give permission to repair all errors:</p>
<dl> 
 
<dd><b>jfs_fsck -v -f /dev/hdb3</b></dd>
</dl>
<p>Check the 5th partition on the 1st hard disk, and report, but do not repair, any errors:</p>
<dl> 
 
<dd><b>jfs_fsck -n /dev/hda5</b></dd> 
 

</dl> <h2>EXIT CODE</h2>
<p>The exit code returned by <b>jfs_fsck</b> represents one of the following conditions:</p>
<dl> 
<dt><b> 0</b></dt> 
<dd>No errors</dd> 
<dt><b> 1</b></dt> 
<dd>File system errors corrected and/or transaction log replayed successfully</dd> 
<dt><b> 2</b></dt> 
<dd>File system errors corrected, system should be rebooted if file system was mounted</dd> 
<dt><b> 4</b></dt> 
<dd>File system errors left uncorrected</dd> 
<dt><b> 8</b></dt> 
<dd>Operational error</dd> 
<dt><b> 16</b></dt> 
<dd>Usage or syntax error</dd> 
<dt><b> 128</b></dt> 
<dd>Shared library error  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>If you find a bug in <b>JFS</b> or <b>jfs_fsck</b>, please report it via the bug tracking system (&quot;Report Bugs&quot; section) of the JFS project web site:</p>
<pre>http://jfs.sourceforge.net/</pre>
<p>Please send as much pertinent information as possible, including the complete output of running <b>jfs_fsck</b> with the <b>-v</b> option on the JFS device.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8), <b><a href="/docs/linux/man/8-jfs_mkfs/">jfs_mkfs</a></b>(8), <b><a href="/docs/linux/man/8-jfs_fscklog/">jfs_fscklog</a></b>(8), <b><a href="/docs/linux/man/8-jfs_tune/">jfs_tune</a></b>(8), <b><a href="/docs/linux/man/8-jfs_logdump/">jfs_logdump</a></b>(8), <b><a href="/docs/linux/man/8-jfs_debugfs/">jfs_debugfs</a></b>(8)</p>
 <h2>AUTHORS</h2>
<pre>Barry Arndt  (barndt@us.ibm.com)
William Braswell, Jr.
</pre>
<p><b>jfs_fsck</b> is maintained by IBM.</p>
<pre>See the JFS project web site for more details:
http://jfs.sourceforge.net/</pre>
