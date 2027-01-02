---
title: "harec(1)"
name: "harec"
section: "1"
letter: "h"
url: "/docs/linux/man/1-harec/"
description: "harec – Hare compiler for POSIX-compatible systems"
---

<p><code>harec</code> – Hare compiler for POSIX-compatible systems</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>harec</code></td> <td>[<code>-h</code>] [<code>-a</code> <var>arch</var>] [<code>-D</code> <var>constant</var>] [<code>-M</code> <var>path</var>] [<code>-m</code> <var>symbol</var>] [<code>-N</code> <var>namespace</var>] [<code>-o</code> <var>output</var>] [<code>-T</code>] [<code>-t</code> <var>typedefs</var>] [<code>-v</code>] input.ha</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The options are as follows:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>Prints the help message and exits.</dd> 
<dt><code>-a</code> <var>arch</var></dt> 
<dd>Set target architecture.</dd> 
<dt><code>-D</code> <var>constant</var></dt> 
<dd>Define a constant.</dd> 
<dt><code>-M</code> <var>path</var></dt> 
<dd>Set module path prefix, to be stripped from error messages.</dd> 
<dt><code>-m</code> <var>symbol</var></dt> 
<dd>Set symbol of hosted main function.</dd> 
<dt><code>-N</code> <var>namespace</var></dt> 
<dd>Override namespace for module.</dd> 
<dt><code>-o</code> <var>output</var></dt> 
<dd>Set output file name.</dd> 
<dt><code>-T</code></dt> 
<dd>Emit tests.</dd> 
<dt><code>-t</code> <var>typedefs</var></dt> 
<dd>Emit typedefs to file.</dd> 
<dt><code>-v</code></dt> 
<dd>Print version and exit.</dd>
</dl>
