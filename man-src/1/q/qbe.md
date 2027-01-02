---
title: "qbe(1)"
name: "qbe"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qbe/"
description: "qbe – small embeddable C compiler backend"
---

<p><code>qbe</code> – small embeddable C compiler backend</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>qbe</code></td> <td>[<code>-h</code>] [<code>-o</code> <var>file</var>] [<code>-t</code> <var>target</var>] [<code>-d</code> <var>flags</var>] [<var>file.ssa</var> | <code>-</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The options are as follows:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>Prints the help message and exits.</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Output to file.</dd> 
<dt><code>-t</code> <var>target</var></dt> 
<dd>Generate for a target among: amd64_sysv (default), amd64_apple, arm64, arm64_apple, riscv.</dd> 
<dt><code>-d</code> <var>flags</var></dt> 
<dd>Dump debug information.</dd>
</dl>
