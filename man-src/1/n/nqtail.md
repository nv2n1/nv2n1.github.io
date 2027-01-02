---
title: "nqtail(1)"
name: "nqtail"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nqtail/"
description: "nqtail – job queue log viewer"
---

<p><code>nqtail</code> – job queue log viewer</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nqtail</code></td> <td>[<code>-a</code>] [<code>-n</code>] [<code>-q</code>] [<var>job id ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>nqtail</code> is a simple utility for “following” the output of nq(1) jobs.</p>
<p>Without arguments, the output of the currently running and queued as-of-now jobs is emitted; else the presented job ids are used.</p>
<p><code>nqtail</code> automatically terminates after the corresponding jobs are done.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Output all log files, even of already finished jobs.</dd> 
<dt><code>-n</code></dt> 
<dd>Don't wait for new output. Can be used to look at enqueued commands.</dd> 
<dt><code>-q</code></dt> 
<dd>Only print the first line of each job output (i.e. the <code>exec</code> line).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>NQDIR</code></dt> 
<dd>Directory where lock files/job output resides, see nq(1).</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>nqtail</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>INTERNALS</h2>
<p>On Linux, <a href="/docs/linux/man/7-inotify/">inotify</a>(7) is used to monitor job output. On FreeBSD and macOS, <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2) is used. On other operating systems, polling is used.</p> <h2>SEE ALSO</h2>
<p>nq(1), nqterm(1)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>nqtail</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
