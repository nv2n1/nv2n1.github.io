---

title: "qstail(1)"
name: "qstail"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qstail/"
description: "qstail - an utility printing the end of a log file starting at the specified pattern."
---

qstail - an utility printing the end of a log file starting at the specified pattern. 

<h2>SYNOPSIS</h2>

 qstail -i &lt;path&gt; -p &lt;pattern&gt;

<h2>DESCRIPTION</h2>

 qstail shows the end of a log file beginning with the line containing the specified pattern. This may be used to show all lines which has been written after a certain event (e.g., server restart) or time stamp.

<h2>OPTIONS</h2>

<dl>
<dt>-i &lt;path&gt;
</dt><dd> Input file to read the data from.
</dd><dt>-p &lt;pattern&gt;
</dt><dd> Search pattern (literal string).</dd></dl>

<h2>SEE ALSO</h2>

 <a HREF="/docs/linux/man/1-qsexec/">qsexec</a>(1), <a HREF="/docs/linux/man/1-qsfilter2/">qsfilter2</a>(1), <a HREF="/docs/linux/man/1-qsgeo/">qsgeo</a>(1), <a HREF="/docs/linux/man/1-qsgrep/">qsgrep</a>(1), <a HREF="/docs/linux/man/1-qshead/">qshead</a>(1), <a HREF="/docs/linux/man/1-qslog/">qslog</a>(1), <a HREF="/docs/linux/man/1-qslogger/">qslogger</a>(1), <a HREF="/docs/linux/man/1-qspng/">qspng</a>(1), <a HREF="/docs/linux/man/1-qsrotate/">qsrotate</a>(1), <a HREF="/docs/linux/man/1-qssign/">qssign</a>(1)

<h2>AUTHOR</h2>

 Pascal Buchbinder, <a rel="nofollow" HREF="http://opensource.adnovum.ch/mod_qos/">http://opensource.adnovum.ch/mod_qos/</a>
