---
title: "minc(1)"
name: "minc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minc/"
description: "minc – incorporate new messages"
---

<p><code>minc</code> – incorporate new messages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>minc</code></td> <td>[<code>-q</code>] <var>dirs ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>minc</code> incorporates new messages in the maildir folders <var>dirs</var> by moving them from new to cur, and adjusting the filenames.</p>
<p>By default, the new filenames are printed, separated by newlines.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-q</code></dt> 
<dd>Quiet: don't print new filenames.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>minc</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="https://cr.yp.to/proto/maildir.html">Using maildir format</a></p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>minc</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
