---
title: "yyextract(1)"
name: "yyextract"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yyextract/"
description: "yyextract – extract grammar rules from a yacc grammar"
---

<p><code>yyextract</code> – extract grammar rules from a yacc grammar</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>yyextract</code></td> <td>[<code>-behyV</code>] [<code>-o</code> <var>file</var>] [<code>-t</code> <var>title</var>] [<code>-w</code> <var>cols</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>yyextract</code> utility extracts the grammar rules from a yacc grammar.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-b</code></dt> 
<dd>Select the Backus-Naur Form (BNF) for the output.</dd> 
<dt><code>-e</code></dt> 
<dd>Select the Extended Backus-Naur Form (EBNF) for the output.</dd> 
<dt><code>-h</code></dt> 
<dd>Output in HTML format.</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Set the output destination to <var>file</var>.</dd> 
<dt><code>-t</code> <var>title</var></dt> 
<dd>Specify the page title for the generated HTML page.</dd> 
<dt><code>-w</code> <var>cols</var></dt> 
<dd>Set the width limit of the output (this sets only the width of the %token header).</dd> 
<dt><code>-y</code></dt> 
<dd>Select the yacc format for the output. This is the default format.</dd> 
<dt><code>-V</code></dt> 
<dd>Print version information on standard output then exit.</dd>
</dl> <h2>NOTES</h2>
<p>The Extended Backus-Naur Form (EBNF) is like the Backus-Naur Form (BNF) but with the empty rules translated with the zero-or-one operator (within the brackets '[' and ']').</p> <h2>AUTHORS</h2>
<p>Sandro Sigala &lt;sandro@sigala.it&gt;</p>
