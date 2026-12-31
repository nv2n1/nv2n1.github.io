---
title: "jfs_logdump(8)"
name: "jfs_logdump"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jfs_logdump/"
description: "jfs_logdump – dump a JFS formatted device's journal log"
---

<p><b>jfs_logdump</b> - dump a JFS formatted device's journal log</p>
 <h2>SYNOPSIS</h2>
<pre><code>jfs_logdump [ -a ] device</code></pre><h2>DESCRIPTION</h2>
<p><b>jfs_logdump</b> dumps the contents of the journal log from the specified JFS formatted device into output file <i>./jfslog.dmp</i>.</p>
<p><i>device</i> is the special file name corresponding to the actual device from which the journal log will be dumped (e.g. <b>/dev/hdb1</b> ). </p>
<p><b>jfs_logdump</b> must be run as root.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Dump the entire contents of the journal log instead of just the committed transactions since the last synch point.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Dump the entire JFS journal log from the 3rd partition of the 2nd hard disk into <i>./jfslog.dmp</i>:</p>
<dl> 
 
<dd><b>jfs_logdump -a /dev/hdb3</b></dd> 
 

</dl> <h2>REPORTING BUGS</h2>
<p>If you find a bug in <b>JFS</b> or <b>jfs_logdump</b>, please report it via the bug tracking system (&quot;Report Bugs&quot; section) of the JFS project web site:</p>
<pre>http://jfs.sourceforge.net/</pre>
<p>Please send as much pertinent information as possible, including any <b>jfs_logdump</b> error messages and the complete output of running <b>jfs_fsck</b> with the <b>-v</b> option on the JFS device.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-jfs_fsck/">jfs_fsck</a></b>(8), <b><a href="/docs/linux/man/8-jfs_mkfs/">jfs_mkfs</a></b>(8), <b><a href="/docs/linux/man/8-jfs_fscklog/">jfs_fscklog</a></b>(8), <b><a href="/docs/linux/man/8-jfs_tune/">jfs_tune</a></b>(8), <b><a href="/docs/linux/man/8-jfs_debugfs/">jfs_debugfs</a></b>(8)</p>
 <h2>AUTHORS</h2>
<pre>Barry Arndt  (barndt@us.ibm.com)
William Braswell, Jr.
</pre>
<p><b>jfs_logdump</b> is maintained by IBM.</p>
<pre>See the JFS project web site for more details:
http://jfs.sourceforge.net/</pre>
