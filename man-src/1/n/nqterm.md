---
title: "nqterm(1)"
name: "nqterm"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nqterm/"
description: "nqterm – job queue wrapper for tmux/screen"
---

<p><code>nqterm</code> – job queue wrapper for tmux/screen</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nqterm</code></td> <td><var>command line ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>nqterm</code> is a tiny wrapper around the nq(1) job queue which automatically spawns a corresponding nqtail(1) watching process in a new <a href="/docs/linux/man/1-tmux/">tmux</a>(1) or <a href="/docs/linux/man/1-screen/">screen</a>(1) window.</p>
<p>You can cancel the nq(1) job by pressing <code>C-c</code> in the job output window.</p>
<p>After the job has finished, the window will close on <code>C-d</code>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>NQDIR</code></dt> 
<dd>Directory where lock files/job output resides, see nq(1).</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>nqterm</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>nq(1), nqtail(1), <a href="/docs/linux/man/1-screen/">screen</a>(1), <a href="/docs/linux/man/1-tmux/">tmux</a>(1)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>nqterm</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
