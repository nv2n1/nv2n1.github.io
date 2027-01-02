---
title: "wtf(6)"
name: "wtf"
section: "6"
letter: "w"
url: "/docs/linux/man/6-wtf/"
description: "wtf – translates acronyms for you"
---

<p><code>wtf</code> – translates acronyms for you</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>wtf</code></td> <td>[<code>-f</code> <var>dbfile</var>] [<code>-t</code> <var>type</var>] [<var>is</var>] <var>acronym</var> <var>...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>wtf</code> utility displays the expansion of the acronyms specified on the command line. If the acronym is unknown, <code>wtf</code> will check to see if the acronym is known by the <a href="/docs/linux/man/1-whatis/">whatis</a>(1) command.</p>
<p>If “is” is specified on the command line, it will be ignored, allowing the fairly natural “wtf is WTF” usage.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-f</code> <var>dbfile</var></dt> 
<dd>Overrides the default acronym database, bypassing the value of the <code>ACRONYMDB</code> variable.</dd> 
<dt><code>-t</code> <var>type</var></dt> 
<dd>Specifies the acronym's type. Simply put, it makes the program use the acronyms database named /usr/share/games/bsdgames/acronyms.type, where <var>type</var> is given by the argument.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>ACRONYMDB</code></dt> 
<dd>The default acronym database may be overridden by setting the environment variable <code>ACRONYMDB</code> to the name of a file in the proper format (acronym[tab]meaning).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/share/games/bsdgames/acronyms</dt> 
<dd>default acronym database.</dd> 
<dt>/usr/share/games/bsdgames/acronyms.comp</dt> 
<dd>computer-related acronym database.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-whatis/">whatis</a>(1)</p> <h2>HISTORY</h2>
<p><code>wtf</code> first appeared in NetBSD 1.5.</p>
