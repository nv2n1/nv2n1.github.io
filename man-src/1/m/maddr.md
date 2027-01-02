---
title: "maddr(1)"
name: "maddr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maddr/"
description: "maddr – extract mail addresses from messages"
---

<p><code>maddr</code> – extract mail addresses from messages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>maddr</code></td> <td>[<code>-ad</code>] [<code>-h</code> <var>headers</var>] [<var>msgs ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>maddr</code> prints, separated by newlines, all mail addresses found in the <var>headers</var> of the specified <var>msgs</var>. (See mmsg(7) for the message argument syntax.)</p>
<p>If no <var>msgs</var> are specified and <code>maddr</code> is used interactively, <code>maddr</code> will operate on the current sequence by default. Otherwise, <code>maddr</code> will read filenames from the standard input.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Only print the addr-spec address, not the display name.</dd> 
<dt><code>-d</code></dt> 
<dd>Only print the display name.</dd> 
<dt><code>-h</code> <var>headers</var></dt> 
<dd>Only search the colon-separated list of <var>headers</var> for mail addresses. Default: ‘<code>from:sender:reply-to:to:cc:bcc:</code>’ and their respective ‘<code>resent-</code>’ variants, if any.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>maddr</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mmsg(7)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>maddr</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
