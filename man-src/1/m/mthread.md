---
title: "mthread(1)"
name: "mthread"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mthread/"
description: "mthread – arrange messages into discussions"
---

<p><code>mthread</code> – arrange messages into discussions</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mthread</code></td> <td>[<code>-vpr</code>] [<code>-S</code> <var>msg</var>] [<var>msgs ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mthread</code> groups messages together in parent/child relationships, based on which messages are replies to which others. (See mmsg(7) for the message argument syntax.)</p>
<p>If no messages are specified, <code>mthread</code> will read filenames from the standard input, or use the default sequence if used interactively.</p>
<p><code>mthread</code> prints the threaded messages separated by newlines and indented according to their depth in the message tree. Unresolved Message-IDs are printed as-is.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-v</code></dt> 
<dd>Do not prune unresolved Message-IDs at the top-level.</dd> 
<dt><code>-p</code></dt> 
<dd>With <code>-S</code>, only add parents, not unrelated subthreads.</dd> 
<dt><code>-r</code></dt> 
<dd>Sort the top-level threads in reverse order (newest threads first).</dd> 
<dt><code>-S</code> <var>msg</var></dt> 
<dd>Treat <var>msg</var> as optional message(s) that will be added to threads only if they are referenced. Threads where all messages are optional are suppressed. You can use <code>-S</code> to add an outbox folder, for example, completing threads where your replies were missing.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mthread</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mmsg(7)</p>
<p><a href="https://www.jwz.org/doc/threading.html">Message threading</a></p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mthread</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
