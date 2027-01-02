---
title: "mdirs(1)"
name: "mdirs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdirs/"
description: "mdirs – list maildir folders, recursively"
---

<p><code>mdirs</code> – list maildir folders, recursively</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mdirs</code></td> <td>[<code>-0a</code>] <var>dirs ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mdirs</code> recursively scans the given <var>dirs</var> for maildir (and maildir++) folders and prints them, separated by newlines.</p>
<p>To <code>mdirs</code>, a maildir folder is a directory containing the directories cur and new. By the maildir++ convention, nested maildir folder names must begin with ‘<code>.</code>’. (This can be disabled using <code>-a</code>).</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-0</code></dt> 
<dd>Print folders separated by a NUL character.</dd> 
<dt><code>-a</code></dt> 
<dd>Traverse into all subfolders, without considering the maildir++ name conventions.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mdirs</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-find/">find</a>(1)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mdirs</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
