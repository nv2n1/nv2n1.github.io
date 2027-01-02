---
title: "cdecl(1)"
name: "cdecl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdecl/"
description: "cdecl – decode C type declarations"
---

<p><code>cdecl</code> – decode C type declarations</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>cdecl</code></td> <td>[<code>-V</code>] [<code>-o</code> <var>file</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>cdecl</code> utility decodes C type declarations producing a verbose description. Casts are accepted as well.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Set the output destination to <var>file</var>.</dd> 
<dt><code>-V</code></dt> 
<dd>Print version information on standard output then exit.</dd>
</dl> <h2>EXAMPLES</h2> <pre>char *s;
void (*signal(int sig, void (*func)(int)))(int);
(const char *)s;
(void (*)(int))signal_function;</pre> <h2>SEE ALSO</h2>
<p>cundecl(1)</p> <h2>STANDARDS</h2>
<p>The <code>cdecl</code> utility is expected to be ANSI X3.159-1989 (“ANSI C89”) compatible.</p> <h2>AUTHORS</h2>
<p>Sandro Sigala &lt;sandro@sigala.it&gt;</p>
