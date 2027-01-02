---
title: "mblaze-sort(1)"
name: "mblaze-sort"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mblaze-sort/"
description: "msort – sort messages"
---

<p><code>msort</code> – sort messages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>msort</code></td> <td>[<code>-r</code>] [<code>-f</code> | <code>-d</code> | <code>-s</code> | <code>-F</code> | <code>-M</code> | <code>-S</code> | <code>-U</code> | <code>-I</code>] [<var>msgs ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>msort</code> sorts messages according to various orders, and prints, separated by newlines, the resulting message names. (See mmsg(7) for the message argument syntax.)</p>
<p>If no messages are specified, <code>msort</code> will read filenames from the standard input, or use the default sequence if used interactively.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-r</code></dt> 
<dd>Reverse order.</dd> 
<dt><code>-f</code></dt> 
<dd>Sort by ‘<code>From:</code>’.</dd> 
<dt><code>-d</code></dt> 
<dd>Sort by date.</dd> 
<dt><code>-s</code></dt> 
<dd>Sort by ‘<code>Subject:</code>’ (modulo various variants of ‘<code>Re:</code>’).</dd> 
<dt><code>-F</code></dt> 
<dd>Sort by filename, using proper order for numbers in filenames.</dd> 
<dt><code>-M</code></dt> 
<dd>Sort by message file modification time.</dd> 
<dt><code>-S</code></dt> 
<dd>Sort by message file size.</dd> 
<dt><code>-U</code></dt> 
<dd>Sort unread messages after read messages.</dd> 
<dt><code>-I</code></dt> 
<dd>Sort flagged messages before unflagged messages.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>msort</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mmsg(7)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>msort</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
