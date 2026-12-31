---
title: "togglesebool(8)"
name: "togglesebool"
section: "8"
letter: "t"
url: "/docs/linux/man/8-togglesebool/"
description: "togglesebool – flip the current value of a SELinux boolean"
---

<p>togglesebool – flip the current value of a SELinux boolean</p> <h2>SYNOPSIS</h2>
<pre><code>togglesebool boolean...</code></pre><h2>DESCRIPTION</h2>
<p><b>togglesebool</b> flips the current value of a list of booleans. If the value is currently a 1, then it will be changed to a 0 and vice versa. Only the &quot;in memory&quot; values are changed; the boot-time settings are unaffected.</p> <h2>AUTHOR</h2>
<p>This man page was written by Steve Grubb &lt;sgrubb@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-booleans/">booleans</a></b>(8), <b><a href="/docs/linux/man/8-getsebool/">getsebool</a></b>(8), <b><a href="/docs/linux/man/8-setsebool/">setsebool</a></b>(8)</p>
