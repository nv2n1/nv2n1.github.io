---
title: "mrefile(1)"
name: "mrefile"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrefile/"
description: "mrefile – move or copy messages between maildir folders"
---

<p><code>mrefile</code> – move or copy messages between maildir folders</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mrefile</code></td> <td>[<code>-k</code>] [<code>-v</code>] [<var>msgs ...</var>] <var>dir</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mrefile</code> moves the <var>msgs</var> given on the command line (or the standard input) into the maildir <var>dir</var>, assigning new filenames but keeping any message flags. Messages are moved directly into the cur/ directory. (See mmsg(7) for the message argument syntax.)</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-k</code></dt> 
<dd>keep the messages in their respective folders, i.e. copy into <var>dir</var>.</dd> 
<dt><code>-v</code></dt> 
<dd>Print each resulting message filename.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mrefile</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mdeliver(1)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mrefile</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
