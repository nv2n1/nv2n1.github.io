---
title: "jfs_fscklog(8)"
name: "jfs_fscklog"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jfs_fscklog/"
description: "jfs_fscklog – extract a JFS fsck service log into a file and/or format and display the extracted file"
---

<p><b>jfs_fscklog</b> - extract a JFS fsck service log into a file and/or format and display the extracted file</p>
 <h2>SYNOPSIS</h2>
<pre><code>jfs_fscklog [ -d ] [ -e device ] [ -f output.file ] [ -p ] [ -V ]</code></pre><h2>DESCRIPTION</h2>
<p><b>jfs_fscklog</b> with option <b>-e</b><i> device</i> extracts the contents of either the most recent or immediately prior (specified with option <b>-p</b>) JFS fsck service log from the specified device, and writes the output to a file. The file name may be specified with the <b>-f</b> option, or the default file name is <i>&lt;pwd&gt;fscklog.new</i>. If the <b>-p</b> option is used, the default file name is <i>&lt;pwd&gt;fscklog.old</i>.</p>
<p><b>jfs_fscklog</b> with option <b>-d</b> formats and displays the contents of the extracted file.</p>
<p><b>jfs_fscklog</b> with options <b>-d</b> and <b>-e</b><i> device</i> extracts and displays the JFS fsck service log.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Format and display a previously extracted JFS fsck service log.</dd> 
<dt><b>-e</b><i> device</i></dt> 
<dd>Extract the JFS fsck service log from <i>device</i> and store it in a file. (<i>device</i> is the special file name corresponding to the actual device from which the fsck log will be extracted (e.g. <b>/dev/hdb1</b> )). </dd> 
<dt><b>-f</b><i> file.name</i></dt> 
<dd>Specify the file name, overriding the default file name. When used with <b>-e</b> <i>device</i>, file.name specifies the name of the file into which the JFS fsck log will be extracted. When used with <b>-d</b>, file.name specifies the name of the extracted file whose contents will be formatted and displayed.</dd>
</dl> <p><i>file.name</i> must be 127 characters or less in length.</p>
<p><i>file.name</i> will be created in the present working directory unless it is fully qualified.</p> <dl> 
<dt><b>-p</b></dt> 
<dd>Extract the prior log (as opposed to the most recent log).</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit (regardless of any other chosen options).</dd>
</dl> <h2>EXAMPLES</h2><p> Extract the most recent JFS fsck log on /dev/hda5 into <i>&lt;pwd&gt;fscklog.new</i>:</p>
<dl> 
 
<dd><b>jfs_fscklog -e /dev/hda5</b></dd>
</dl>
<p>Extract the most recent JFS fsck log on /dev/hdb3 into <i>/temp/l9651107.log</i>:</p>
<dl> 
 
<dd><b>jfs_fscklog -e /dev/hdb3 -f /temp/l9651107.log</b></dd>
</dl>
<p>Display the JFS fsck log that was extracted into <i>/temp/l9651107.log</i>:</p>
<dl> 
 
<dd><b>jfs_fscklog -d -f /temp/l9651107.log</b></dd>
</dl>
<p>Extract and display the previous JFS fsck log from /dev/hda8:</p>
<dl> 
 
<dd><b>jfs_fscklog -e /dev/hda8 -d -p</b></dd> 
 

</dl> <h2>REPORTING BUGS</h2>
<p>If you find a bug in <b>JFS</b> or <b>jfs_fscklog,</b> please report it via the bug tracking system (&quot;Report Bugs&quot; section) of the JFS project web site:</p>
<pre>http://jfs.sourceforge.net/</pre>
<p>Please send as much pertinent information as possible, including any <b>jfs_fscklog</b> error messages and the complete output of running <b>jfs_fsck</b> with the <b>-v</b> option on the JFS device.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-jfs_fsck/">jfs_fsck</a></b>(8), <b><a href="/docs/linux/man/8-jfs_mkfs/">jfs_mkfs</a></b>(8), <b><a href="/docs/linux/man/8-jfs_tune/">jfs_tune</a></b>(8), <b><a href="/docs/linux/man/8-jfs_logdump/">jfs_logdump</a></b>(8), <b><a href="/docs/linux/man/8-jfs_debugfs/">jfs_debugfs</a></b>(8)</p>
 <h2>AUTHOR</h2>
<pre>Barry Arndt  (barndt@us.ibm.com)
</pre>
<p><b>jfs_fscklog</b> is maintained by IBM.</p>
<pre>See the JFS project web site for more details:
http://jfs.sourceforge.net/</pre>
