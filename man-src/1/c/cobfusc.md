---
title: "cobfusc(1)"
name: "cobfusc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cobfusc/"
description: "cobfusc – make a C source file unreadable but compilable"
---

<p><code>cobfusc</code> – make a C source file unreadable but compilable</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>cobfusc</code></td> <td>[<code>-AabdemntxV</code>] [<code>-c</code> <var>case</var>] [<code>-f</code> <var>suffix</var>] [<code>-g</code> <var>file</var>] [<code>-i</code> <var>idobf</var>] <br/> [<code>-o</code> <var>file</var>] [<code>-p</code> <var>prefix</var>] [<code>-r</code> <var>file</var>] [<code>-s</code> <var>seed</var>] [<code>-u</code> <var>file</var>] [<code>-w</code> <var>cols</var>] <br/> [<code>-z</code> <var>file</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This document contains only a brief description of <code>cobfusc</code>. For a more complete documentation, please read the Info file or the Texinfo manual.</p>
<p>The <code>cobfusc</code> utility converts the input file, written in the C language, into a human unreadable one, but compilable. The main work is converting every identifier into a meaningless one, removing any comment and compacting all the white-spaces when they are not required.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-A</code></dt> 
<dd>Enable a heavy obfuscation for the source file. This is equivalent to the <code>-ademt</code> <code>-i</code> <var>numeric</var> options. The digraphize option is not enabled by default since the Amendement 1 (1994) changes to ANSI X3.159-1989 (“ANSI C89”) are supported only by few C compilers.</dd> 
<dt><code>-a</code></dt> 
<dd>Garble every string with octal escapes.</dd> 
<dt><code>-b</code></dt> 
<dd>Enable the digraphize mode.</dd> 
<dt><code>-c</code> <var>no | lower | upper | screw | random</var></dt> 
<dd>Set the identifier case obfuscation mode.</dd> 
<dt><code>-d</code></dt> 
<dd>Compact the macros removing backslashes and white-spaces when they are not required.</dd> 
<dt><code>-e</code></dt> 
<dd>Compact the white-spaces when they are not required.</dd> 
<dt><code>-f</code> <var>suffix</var></dt> 
<dd>Put the output of each processed file in a separate file with <var>suffix</var> appended to file name instead of standard output. This is useful when processing a package with a lot of source files.</dd> 
<dt><code>-g</code> <var>file</var></dt> 
<dd>Add first the identifiers contained in <var>file</var> to the obfuscation table. Useful when those identifiers are shared between two or more source files.</dd> 
<dt><code>-i</code> <var>no | numeric | word | random</var></dt> 
<dd>Set the identifier obfuscation mode.</dd> 
<dt><code>-m</code></dt> 
<dd>Strip the comments.</dd> 
<dt><code>-n</code></dt> 
<dd>Garble integers with expressions.</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Set the output destination to <var>file</var>.</dd> 
<dt><code>-p</code> <var>prefix</var></dt> 
<dd>Specify the prefix to use when generating the identifiers.</dd> 
<dt><code>-r</code> <var>file</var></dt> 
<dd>Tell <code>cobfusc</code> that the identifiers contained in <var>file</var> must not be obfuscated.</dd> 
<dt><code>-s</code> <var>seed</var></dt> 
<dd>Specify the seed for generating the random numbers.</dd> 
<dt><code>-t</code></dt> 
<dd>Enable the trigraphize mode.</dd> 
<dt><code>-u</code></dt> 
<dd>Dump the symbol table to <var>file</var>.</dd> 
<dt><code>-V</code></dt> 
<dd>Print version information on standard output then exit.</dd> 
<dt><code>-w</code></dt> 
<dd>Set the width limit of the output.</dd> 
<dt><code>-x</code></dt> 
<dd>Exclusive mode; obfuscate only the identifiers specified by the <code>-g</code> and <code>-z</code> parameters.</dd> 
<dt><code>-z</code> <var>file</var></dt> 
<dd>Add the identifiers pairs contained in <var>file</var> to the obfuscation table.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cunloop(1), <a href="/docs/linux/man/1-indent/">indent</a>(1)</p> <h2>AUTHORS</h2>
<p>Sandro Sigala &lt;sandro@sigala.it&gt;</p>
