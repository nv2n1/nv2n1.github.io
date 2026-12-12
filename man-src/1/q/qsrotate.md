---

title: "qsrotate(1)"
name: "qsrotate"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qsrotate/"
description: "qsrotate - a log rotation tool (similar to Apache's rotatelogs)."
---

qsrotate - a log rotation tool (similar to Apache's rotatelogs). 

<h2>SYNOPSIS</h2>

 qsrotate -o &lt;file&gt; [-s &lt;sec&gt; [-t &lt;hours&gt;]] [-f] [-z] [-g &lt;num&gt;] [-u &lt;name&gt;] [-p]

<h2>DESCRIPTION</h2>

 qsrotate reads from stdin (piped log) and writes the data to the provided file rotating the file after the specified time.

<h2>OPTIONS</h2>

<dl>
<dt>-o &lt;file&gt;
</dt><dd> Output log file to write the data to (use an absolute path).
</dd><dt>-s &lt;sec&gt;
</dt><dd> Rotation interval in seconds, default are 86400 seconds.
</dd><dt>-t &lt;hours&gt;
</dt><dd> Offset to UTC (enables also DST support), default is 0.
</dd><dt>-b &lt;bytes&gt;
</dt><dd> File size limitation (default are 2147352576 bytes).
</dd><dt>-f
</dt><dd> Forced log rotation even no data is written.
</dd><dt>-z
</dt><dd> Compress (gzip) the rotated file.
</dd><dt>-g &lt;num&gt;
</dt><dd> Generations (number of files to keep).
</dd><dt>-u &lt;name&gt;
</dt><dd> Become another user, e.g. www-data.
</dd><dt>-p
</dt><dd> Writes data also to stdout (for piped logging).</dd></dl>

<h2>EXAMPLE</h2>

 
&nbsp;&nbsp;TransferLog&nbsp;&quot;|qsrotate -f -z -g 3 -o&nbsp;/dest/file -s 86400&quot; 

 The name of the rotated file will be /dest/filee.YYYYmmddHHMMSS where YYYYmmddHHMMSS is the system time at which the data has been rotated.

<h2>NOTE</h2>

 Each qsrotate instance must use an individual file.

<h2>SEE ALSO</h2>

 <a HREF="/docs/linux/man/1-qsexec/">qsexec</a>(1), <a HREF="/docs/linux/man/1-qsfilter2/">qsfilter2</a>(1), <a HREF="/docs/linux/man/1-qsgeo/">qsgeo</a>(1), <a HREF="/docs/linux/man/1-qsgrep/">qsgrep</a>(1), <a HREF="/docs/linux/man/1-qshead/">qshead</a>(1), <a HREF="/docs/linux/man/1-qslog/">qslog</a>(1), <a HREF="/docs/linux/man/1-qslogger/">qslogger</a>(1), <a HREF="/docs/linux/man/1-qspng/">qspng</a>(1), <a HREF="/docs/linux/man/1-qssign/">qssign</a>(1), <a HREF="/docs/linux/man/1-qstail/">qstail</a>(1)

<h2>AUTHOR</h2>

 Pascal Buchbinder, <a rel="nofollow" HREF="http://opensource.adnovum.ch/mod_qos/">http://opensource.adnovum.ch/mod_qos/</a>
