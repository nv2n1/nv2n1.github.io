---
title: "start-avarice(1)"
name: "start-avarice"
section: "1"
letter: "s"
url: "/docs/linux/man/1-start-avarice/"
description: "start-avarice – launch avarice in detached mode"
---

<p>start-avarice – launch avarice in detached mode</p> <h2>SYNOPSIS</h2>
<pre><code>start-avarice [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>start-avarice</b> is a helper to launch <b>avarice</b> in detached mode. <b>avarice</b> will be listening in GDB mode on local port <b>6423</b>. You can then connect from <b>avr-gdb</b> like so:</p>
<dl> 
 
<dd>(gdb) target remote localhost:6423</dd>
</dl>
<p>Other running instances of <b>avarice</b> are killed first.</p>
<p>If the optional argument <i>file</i> is specified, the target is first erased, and then programmed with this file. Note that this feature has been deprecated though, and may disappear anytime in the future.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>AVARICE_ARGS</dt> 
<dd>Additional arguments to pass on to <b>avarice</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-avarice/">avarice</a></b>(1), <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1), <b>kill-avarice</b>(1).</p>
