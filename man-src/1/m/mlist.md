---
title: "mlist(1)"
name: "mlist"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlist/"
description: "mlist – list and filter messages"
---

<p><code>mlist</code> – list and filter messages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mlist</code></td> <td>[<code>-DFPRST</code>] [<code>-X</code> <var>str</var>] <br/> [<code>-dfprst</code>] [<code>-x</code> <var>str</var>] <br/> [<code>-N</code> | <code>-n</code> | <code>-C</code> | <code>-c</code>] <br/> [<code>-i</code>] [<var>dirs ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mlist</code> lists messages in the specified maildir folders <var>dirs</var>, separated by newlines. If used non-interactively with no specified folders, <code>mlist</code> reads directory names from the standard input.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-D</code></dt> 
<dd>Only list messages marked as draft.</dd> 
<dt><code>-F</code></dt> 
<dd>Only list messages marked as flagged.</dd> 
<dt><code>-P</code></dt> 
<dd>Only list messages marked as passed (resent/forwarded/bounced).</dd> 
<dt><code>-R</code></dt> 
<dd>Only list messages marked as replied-to.</dd> 
<dt><code>-S</code></dt> 
<dd>Only list messages marked as seen.</dd> 
<dt><code>-T</code></dt> 
<dd>Only list messages marked as trashed.</dd> 
<dt><code>-X</code> <var>str</var></dt> 
<dd>Only list messages marked with the characters in <var>str</var>.</dd> 
<dt><code>-d</code></dt> 
<dd>Don't list messages marked as draft.</dd> 
<dt><code>-f</code></dt> 
<dd>Don't list messages marked as flagged.</dd> 
<dt><code>-p</code></dt> 
<dd>Don't list messages marked as passed (resent/forwarded/bounced).</dd> 
<dt><code>-r</code></dt> 
<dd>Don't list messages marked as replied-to.</dd> 
<dt><code>-s</code></dt> 
<dd>Don't list messages marked as seen.</dd> 
<dt><code>-t</code></dt> 
<dd>Don't list messages marked as trashed.</dd> 
<dt><code>-x</code> <var>str</var></dt> 
<dd>Don't list messages marked with the characters in <var>str</var>. (Remember to use uppercase characters.)</dd> 
<dt><code>-C</code></dt> 
<dd>Only list messages in cur.</dd> 
<dt><code>-N</code></dt> 
<dd>Only list messages in new.</dd> 
<dt><code>-c</code></dt> 
<dd>Don't list messages in cur.</dd> 
<dt><code>-n</code></dt> 
<dd>Don't list messages in new.</dd> 
<dt><code>-i</code></dt> 
<dd>Don't print filenames. Instead, print a one-line summary for each folder, showing the number of unseen, flagged and total messages, along with the folder name. If any of the message selection flags are used, the number of matching messages is printed as well. If two or more folders are specified, a total for all folders will also be printed at the end.</dd>
</dl>
<p>Multiple options are regarded as a conjunction.</p> <h2>EXIT STATUS</h2>
<p>The <code>mlist</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-find/">find</a>(1)</p>
<p><a href="https://cr.yp.to/proto/maildir.html">Using maildir format</a></p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mlist</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
