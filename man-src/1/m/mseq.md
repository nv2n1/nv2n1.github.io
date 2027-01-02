---
title: "mseq(1)"
name: "mseq"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mseq/"
description: "mseq – manipulate message sequences"
---

<p><code>mseq</code> – manipulate message sequences</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mseq</code></td> <td>[<code>-fr</code>] [<code>-c</code> <var>msg</var>] <var>msgs ...</var></td> </tr>
</table><table> <tr> <td><code>mseq</code></td> <td><code>-S</code> [<code>-fr</code>] &lt; <var>sequence</var></td> </tr>
</table><table> <tr> <td><code>mseq</code></td> <td><code>-A</code> [<code>-fr</code>] &lt; <var>sequence</var></td> </tr>
</table><table> <tr> <td><code>mseq</code></td> <td><code>-C</code> <var>msg</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mseq</code> prints, fixes and sets the message sequence. (See mmsg(7) for the message argument syntax.)</p>
<p>If no <var>msgs</var> are passed and <code>mseq</code> is used interactively, <code>mseq</code> prints all messages in the sequence.</p>
<p>With <code>-S</code> or <code>-A</code>, <code>mseq</code> will replace (resp. append) the default sequence. If the standard output is not a terminal, the new sequence is also printed.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code> <var>msg</var></dt> 
<dd>Behave as if <var>msg</var> was the current message.</dd> 
<dt><code>-f</code></dt> 
<dd>Fix non-existing filenames by searching for a message with the same maildir id (but different flags).</dd> 
<dt><code>-r</code></dt> 
<dd>Remove leading indentation from the filenames.</dd> 
<dt><code>-S</code></dt> 
<dd>Set the message sequence to the filenames passed on standard input.</dd> 
<dt><code>-A</code></dt> 
<dd>Like <code>-S</code>, but append to the message sequence instead of replacing it.</dd> 
<dt><code>-C</code> <var>msg</var></dt> 
<dd>Set the current message to <var>msg</var> and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>MBLAZE</code></dt> 
<dd>Directory containing mblaze configuration. (Default: $HOME/.mblaze)</dd> 
<dt><code>MAILCUR</code></dt> 
<dd>Symbolic link referring to the current message. (Default: ${MBLAZE:-$HOME/.mblaze}/cur)</dd> 
<dt><code>MAILDOT</code></dt> 
<dd>When set to a filename, overrides the current message. (Prefer using <code>-c</code> instead.)</dd> 
<dt><code>MAILSEQ</code></dt> 
<dd>File were the sequence is stored. (Default: ${MBLAZE:-$HOME/.mblaze}/seq)</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mseq</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mmsg(7)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mseq</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
