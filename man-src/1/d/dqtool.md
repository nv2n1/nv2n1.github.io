---
title: "dqtool(1)"
name: "dqtool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dqtool/"
description: "dqtool – Display the contents of a disk-buffer file created with"
---

<p>dqtool – Display the contents of a disk-buffer file created with</p> <h2>SYNOPSIS</h2>
<pre><code>dqtool [command] [options]</code></pre><h2>DESCRIPTION</h2>
<p>NOTE: The dqtool application is distributed with the system logging application, and is usually part of the syslog-ng package. The latest version of the syslog-ng application is available at the <b>official syslog-ng website</b>[1].</p>
<p>This manual page is only an abstract, for the complete documentation of syslog-ng, see <b>The Administrator Guide</b>[2].</p>
<p>The <b>dqtool</b> application is a utility that can be used to display and format the messages stored in a disk-buffer file.</p> <h2>THE CAT COMMAND</h2>
<p><b>cat</b> [options] [file]</p>
<p>Use the <b>cat</b> command to display the log messages stored in the disk-buffer (also called disk-queue) file, and also information from the header of the disk queue file. The messages are printed to the standard output (stdout), so it is possible to use grep and other tools to find particular log messages, e.g., <b>dqtool cat /var/log/messages.lgs |grep 192.168.1.1</b>.</p>
<p>The <b>cat</b> command has the following options:</p>
<p><b>--debug</b> or <b>-d</b></p>
<p>Print diagnostic and debugging messages to stderr.</p>
<p><b>--help</b> or <b>-h</b></p>
<p>Display a brief help message.</p>
<p><b>--template=&lt;template&gt;</b> or <b>-t</b></p>
<p>Format the messages using the specified template.</p>
<p><b>--verbose</b> or <b>-v</b></p>
<p>Print verbose messages to stderr.</p>
<p><b>--version</b> or <b>-V</b></p>
<p>Display version information.</p>
<p>Example:</p>
 <pre>./dqtool cat ../var/syslog-ng-00000.qf</pre> <p>The output looks like:</p>
 <pre>Disk-buffer state loaded; filename='../var/syslog-ng-00000.qf', qout_length='65', qbacklog_length='0', qoverflow_length='9205', qdisk_length='0'
Mar  3 10:52:05 tristram localprg[1234]: seq: 0000011630, runid: 1267609923, stamp: 2010-03-03T10:52:05 PADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADD
Mar  3 10:52:05 tristram localprg[1234]: seq: 0000011631, runid: 1267609923, stamp: 2010-03-03T10:52:05 PADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADDPADD</pre> <h2>FILES</h2>
<p>/usr/bin/dqtool</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-syslog-ng-conf/">syslog-ng.conf</a></b>(5)</p>
<p><b><a href="/docs/linux/man/8-syslog-ng/">syslog-ng</a></b>(8)</p>

<p><br/>
<b>Note</b>
</p><p>For the detailed documentation of see <b></b><b>The 4.8 Administrator Guide</b>[2]</p>
<p>If you experience any problems or need help with syslog-ng, visit the <b></b><b>syslog-ng mailing list</b>[3].</p>
<p>For news and notifications about of syslog-ng, visit the <b></b><b>syslog-ng blogs</b>[4].</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by the Balabit Documentation Team &lt;documentation@balabit.com&gt;.</p>  <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>official syslog-ng website</dd>
</dl>
<p>https://www.balabit.com/log-management</p>
<dl> 
<dt> 2.</dt> 
<dd>The Administrator Guide</dd>
</dl>
<p>https://www.syslog-ng.com/technical-documents/doc/syslog-ng-open-source-edition/3.37/administration-guide</p>
<dl> 
<dt> 3.</dt> 
<dd><b>syslog-ng mailing list</b></dd>
</dl>
<p>https://lists.balabit.hu/mailman/listinfo/syslog-ng</p>
<dl> 
<dt> 4.</dt> 
<dd><b>syslog-ng blogs</b></dd>
</dl>
<p>https://syslog-ng.org/blogs/</p>
