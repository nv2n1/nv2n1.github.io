---
title: "mflag(1)"
name: "mflag"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mflag/"
description: "mflag – manipulate maildir message flags"
---

<p><code>mflag</code> – manipulate maildir message flags</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mflag</code></td> <td>[<code>-DFPRST</code>] [<code>-X</code> <var>str</var>] <br/> [<code>-dfprst</code>] [<code>-x</code> <var>str</var>] <br/> [<code>-v</code>] [<var>msgs ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mflag</code> changes the flags of the specified maildir <var>msgs</var> according to the options supplied. (See mmsg(7) for the message argument syntax.)</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-D</code></dt> 
<dd>Mark <var>msgs</var> as draft.</dd> 
<dt><code>-F</code></dt> 
<dd>Mark <var>msgs</var> as flagged.</dd> 
<dt><code>-P</code></dt> 
<dd>Mark <var>msgs</var> as passed (resent/forwarded/bounced).</dd> 
<dt><code>-R</code></dt> 
<dd>Mark <var>msgs</var> as replied.</dd> 
<dt><code>-S</code></dt> 
<dd>Mark <var>msgs</var> as seen.</dd> 
<dt><code>-T</code></dt> 
<dd>Mark <var>msgs</var> as trashed.</dd> 
<dt><code>-X</code> <var>str</var></dt> 
<dd>Mark <var>msgs</var> with the characters in <var>str</var>.</dd> 
<dt><code>-d</code></dt> 
<dd>Unmark <var>msgs</var> as draft.</dd> 
<dt><code>-f</code></dt> 
<dd>Unmark <var>msgs</var> as flagged.</dd> 
<dt><code>-p</code></dt> 
<dd>Unmark <var>msgs</var> as passed (resent/forwarded/bounced).</dd> 
<dt><code>-r</code></dt> 
<dd>Unmark <var>msgs</var> as replied.</dd> 
<dt><code>-s</code></dt> 
<dd>Unmark <var>msgs</var> as seen.</dd> 
<dt><code>-t</code></dt> 
<dd>Unmark <var>msgs</var> as trashed.</dd> 
<dt><code>-x</code> <var>str</var></dt> 
<dd>Unmark <var>msgs</var> with the characters in <var>str</var>. (Remember to use uppercase characters.)</dd> 
<dt><code>-v</code></dt> 
<dd>Read messages from the standard input (or use the whole current sequence, if used interactively) and print the transformed list of filenames. This can be used to keep the sequence intact in the case of renames.</dd>
</dl>
<p>Note that the link to ${MBLAZE:-$HOME/.mblaze}/cur is updated in all cases, when affected.</p> <h2>EXIT STATUS</h2>
<p>The <code>mflag</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mmsg(7)</p>
<p><a href="https://cr.yp.to/proto/maildir.html">Using maildir format</a></p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mflag</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
