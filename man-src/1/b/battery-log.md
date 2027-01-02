---
title: "battery-log(1)"
name: "battery-log"
section: "1"
letter: "b"
url: "/docs/linux/man/1-battery-log/"
description: "battery-log – Extract battery statistics"
---

<p>battery-log – Extract battery statistics</p> <h2>SYNOPSIS</h2>
<pre><code>battery-log files ...</code></pre><h2>DESCRIPTION</h2>
<p>Extract battery statistics from the given files to stdout.</p>
<p>Files with an extension of .gz will uncompressed automatically.</p>
<p>If no files are specified, data will be extracted from <b>/var/log/battery-stats*</b></p> <h2>OPTIONS</h2>
<p>There are no options.</p> <h2>EXIT STATUS</h2>
<p>If any of the files cannot be opened, a non-zero exit code will result.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Karl E. Jorgensen &lt;karl@jorgensen.com&gt;, for the Debian GNU/Linux system (but may be used by others).</p> <h2>SEE ALSO</h2>
<p>battery-stats (5), <br/> battery-stats-collector (8) <br/> Newer versions of this program may (or may not) be available at <i>http://karl.jorgensen.com/battery-stats</i></p>
