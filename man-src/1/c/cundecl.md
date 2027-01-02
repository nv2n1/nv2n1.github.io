---
title: "cundecl(1)"
name: "cundecl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cundecl/"
description: "cundecl – encode C type declarations"
---

<p><code>cundecl</code> – encode C type declarations</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>cundecl</code></td> <td>[<code>-V</code>] [<code>-o</code> <var>file</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>cundecl</code> utility reads a verbose english description and produces a C type declaration. Casts are accepted as well.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Set the output destination to <var>file</var>.</dd> 
<dt><code>-V</code></dt> 
<dd>Print version information on standard output then exit.</dd>
</dl> <h2>EXAMPLES</h2> <pre>declare s as pointer to char;
declare x as function (fmt as pointer to const char, ...) returning int;
cast s into pointer to const char;
cast f into pointer to function (int) returning void;</pre> <h2>SEE ALSO</h2>
<p>cdecl(1)</p> <h2>STANDARDS</h2>
<p>The <code>cundecl</code> utility is expected to be ANSI X3.159-1989 (“ANSI C89”) compatible.</p> <h2>AUTHORS</h2>
<p>Sandro Sigala &lt;sandro@sigala.it&gt;. Based on <code>cdecl</code> written and put in the public domain by Graham Ross.</p>
