---
title: "readproctitle(8)"
name: "readproctitle"
section: "8"
letter: "r"
url: "/docs/linux/man/8-readproctitle/"
description: "readproctitle – maintains an automatically rotated log in memory for inspection by ps(1)."
---

<p>readproctitle – maintains an automatically rotated log in memory for inspection by <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1).</p>
<p>readproctitle is available in daemontools 0.75 and above.</p> <h2>SYNOPSIS</h2>
<pre><code>readproctitle L D</code></pre><h2>DESCRIPTION</h2>
<p><i>L</i> consists of any number of arguments. <i>D</i> is one argument consisting of at least five dots.</p>
<p><b>readproctitle</b> reads data into the end of <i>D</i>, shifting <i>D</i> to the left to make room. This means that the most recent data is visible to process-listing tools such as <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1). <b>readproctitle</b> always leaves three dots at the left of <i>D</i>.</p>
<p>For example, if</p>
<p> <br/> readproctitle io errors: ....................</p>
<p>reads the data</p>
<p> <br/> fatal error xyz <br/> warning abc</p>
<p>then its command-line arguments change to</p>
<p> <br/> readproctitle io errors: ... xyz!warning abc!</p>
<p>with a newline character in place of each !. Process-listing tools typically show the newline character as ? or \n.</p>
<p><b>readproctitle</b> exits when it reaches the end of input.</p>
<p>Beware that most implementations of <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) have small argument-length limits. These limits apply to the total length of <b>readproctitle</b> <i>L</i> <i>D</i>. I have not seen a system with a limit below 512 bytes.</p> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscanboot(8), svscan(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8), setlock(8), <a href="/docs/linux/man/1-ps/">ps</a>(1)</p>
<p> <br/> http://cr.yp.to/daemontools.html <br/> http://cr.yp.to/slashcommand.html</p>
