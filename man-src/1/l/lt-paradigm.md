---
title: "lt-paradigm(1)"
name: "lt-paradigm"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lt-paradigm/"
description: "lt-paradigm – generate listings from a compiled transducer"
---

<p><code>lt-paradigm</code> – generate listings from a compiled transducer</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lt-paradigm</code></td> <td>[<code>-a</code> | <code>-s</code> | <code>-z</code> | <code>-h</code>] [<code>-e</code> <var>TAG</var>] <var>fst_file</var> [<var>input_file</var> [<var>output_file</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lt-paradigm</code> prints paths matching input patterns from a transducer</p>
<dl> 
<dt><var>fst_file</var></dt> 
<dd>The compiled transducer</dd> 
<dt><var>input_file</var></dt> 
<dd>A list of patterns to be extracted, separated by newlines or nulls</dd> 
<dt><var>output_file</var></dt> 
<dd>All paths matching the patterns in input_file. Each path is terminated by a newline and groups are separated by the separator used in the input.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code> <code>--analyser</code></dt> 
<dd>Match patterns on the right side of the transducer rather than the left.</dd> 
<dt><code>-e</code> <var>TAG</var> <code>--exclude</code> <var>TAG</var></dt> 
<dd>When expanding &lt;*&gt;, do use <var>TAG</var></dd> 
<dt><code>-s</code> <code>--sort</code></dt> 
<dd>Sort the output for each pattern.</dd> 
<dt><code>-z</code> <code>--null-flush</code></dt> 
<dd>No-op, included for compatibility.</dd> 
<dt><code>-h</code> <code>--help</code></dt> 
<dd>Prints a short help message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>lt-expand(1), hfst-expand(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022 Apertium This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
