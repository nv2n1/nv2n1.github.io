---
title: "i3-dump-log(1)"
name: "i3-dump-log"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-dump-log/"
description: "i3-dump-log – dumps the i3 SHM log"
---

<p>i3-dump-log – dumps the i3 SHM log</p> <h2>SYNOPSIS</h2>
<pre><code>i3-dump-log [-s &lt;socketpath&gt;] [-f]</code></pre><h2>DESCRIPTION</h2>
<p>Debug versions of i3 automatically use 1% of your RAM (but 25 MiB max) to store full debug log output. This is extremely helpful for bugreports and figuring out what is going on, without permanently logging to a file.</p>
<p>With i3-dump-log, you can dump the SHM log to stdout.</p>
<p>The -f flag works like tail -f, i.e. the process does not terminate after dumping the log, but prints new lines as they appear.</p> <h2>EXAMPLE</h2>
<p>i3-dump-log | gzip -9 &gt; /tmp/i3-log.gz</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-i3/">i3</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg and contributors</p>
