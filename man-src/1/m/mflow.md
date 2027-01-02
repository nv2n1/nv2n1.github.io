---
title: "mflow(1)"
name: "mflow"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mflow/"
description: "mflow – reflow format=flowed plain text messages"
---

<p><code>mflow</code> – reflow format=flowed plain text messages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mflow</code></td> <td>[<code>-f</code>] [<code>-q</code>] [<code>-w</code> <var>width</var>] &lt; <var>file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mflow</code> reformats the standard input according to the rules of RFC 3676. <code>PIPE_CONTENTTYPE</code> is inspected, making this a suitable filter for ‘text/plain’ messages for mshow(1). Messages not specified as ‘format=flowed’ are output unchanged.</p>
<p>Text is reflowed (where allowed) to fit the width given in the environment variable <code>COLUMNS</code>, the terminal width, or 80 characters by default.</p>
<p>If defined, the environment variable <code>MAXCOLUMNS</code> specifies the maximum line length.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-f</code></dt> 
<dd>Force wrapping of long lines.</dd> 
<dt><code>-q</code></dt> 
<dd>Prefix lines with ‘<code>&gt;</code>’. Can be used multiple times.</dd> 
<dt><code>-w</code> <var>width</var></dt> 
<dd>Set maximum line length to <var>width</var>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mflow</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mshow(1)</p>
<p><cite>R. Gellens, The Text/Plain Format and DelSp Parameters, RFC 3676, February 2004.</cite></p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mflow</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
