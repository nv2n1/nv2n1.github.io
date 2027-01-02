---
title: "psdots(1)"
name: "psdots"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psdots/"
description: "psdots – Present the content of an PS as a sequence of characters"
---

<p><code>psdots</code> – Present the content of an PS as a sequence of characters</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>psdots</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-max</code> <var>max_pkts</var> | <code>-m</code> <var>max_pkts</var>] <var>in_file</var> | <code>-stdin</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Present the content of a Program Stream file as a sequence of <br/> characters, representing the packets.</p> <h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is an H.222 Program Stream file (but see <code>-stdin</code>)</dd>
</dl> <h3>Switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input from standard input, instead of a file</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output a description of the characters used</dd> 
<dt><code>-max</code> <var>max_pkts</var>, <code>-m</code> <var>max_pkts</var></dt> 
<dd>Maximum number of PS packets to read</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
