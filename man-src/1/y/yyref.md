---
title: "yyref(1)"
name: "yyref"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yyref/"
description: "yyref – generate cross-reference for yacc input"
---

<p><code>yyref</code> – generate cross-reference for yacc input</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>yyref</code></td> <td>[<code>-V</code>] [<code>-o</code> <var>file</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>yyref</code> generates cross-references for <code>yacc</code> input files. The output consists of a number listing of the header and rules part, followed by the cross-reference.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-o</code></dt> 
<dd>Set the output destination to <var>file</var>.</dd> 
<dt><code>-V</code></dt> 
<dd>Print version information on standard output then exit.</dd>
</dl> <h2>BUGS</h2>
<p>This utility requires a complete rewrite because of fixed static memory allocation usage.</p> <h2>AUTHORS</h2>
<p>Sandro Sigala &lt;sandro@sigala.it&gt;.</p>
<p>Based on <code>yyxref</code> written and put in the public domain by Cathy Taylor.</p>
