---
title: "runit-runlevel(8)"
name: "runit-runlevel"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runit-runlevel/"
description: "runlevel – SysV-init compatibility layer"
---

<p>runlevel – SysV-init compatibility layer</p> <h2>SYNOPSIS</h2>
<pre><code>/sbin/runlevel</code></pre><h2>DESCRIPTION</h2>
<p>This program always prints a compatibility string that is used by <b>update-rc.d</b> program and by some other initscript, like <b>kexec.</b> <br/> During stage 2 the <i>`N</i> <i>2'</i> string is printed. <br/> During stage 3, if runit was told to reboot the system, the <i>`N</i> <i>6'</i> string is printed; a <i>`N</i> <i>0'</i> string is printed otherwise.</p> <h2>SEE ALSO</h2>
<p><b>runit(8),</b> <b><a href="/docs/linux/man/8-update-rc-d/">update-rc.d</a></b>(8)</p>
