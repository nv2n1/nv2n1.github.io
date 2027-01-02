---
title: "mmkdir(1)"
name: "mmkdir"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmkdir/"
description: "mmkdir – create new maildir folders"
---

<p><code>mmkdir</code> – create new maildir folders</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mmkdir</code></td> <td><var>dir ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mmkdir</code> creates new maildir folders.</p>
<p>Parent directories are created as needed, and attempting to create an existing maildir is not an error.</p>
<p>New maildir folders are created with mode 0700, i.e. readable and writable by the owner only.</p> <h2>EXIT STATUS</h2>
<p>The <code>mmkdir</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mkdir/">mkdir</a>(1)</p>
<p><a href="https://cr.yp.to/proto/maildir.html">Using maildir format</a></p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>CAVEATS</h2>
<p><code>mmkdir</code> does not support maildir++, you need to transform nested maildir++ folder names yourself.</p> <h2>LICENSE</h2>
<p><code>mmkdir</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
