---

title: "look(1)"
name: "look"
section: "1"
letter: "l"
url: "/docs/linux/man/1-look/"
description: "look – find lines in a sorted list"
---

<p>look – find lines in a sorted list</p> <h2>SYNOPSIS</h2>
<pre><code>look [ -dfnixtc ] [ string ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Look</i> consults a sorted <i>file</i> and prints all lines that begin with <i>string</i>. It uses binary search.</p>
<p>The following options are recognized. Options <b>dfnt</b> affect comparisons as in <i><a href="/docs/linux/man/1-sort/">sort</a></i>(1).</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Interactive. There is no <i>string</i> argument; instead <i>look</i> takes lines from the standard input as strings to be looked up.</dd> 
<dt><b>-x</b></dt> 
<dd>Exact. Print only lines of the file whose key matches <i>string</i> exactly.</dd> 
<dt><b>-d</b></dt> 
<dd>`Directory' order: only letters, digits, tabs and blanks participate in comparisons.</dd> 
<dt><b>-f</b></dt> 
<dd>Fold. Upper case letters compare equal to lower case.</dd> 
<dt><b>-n</b></dt> 
<dd>Numeric comparison with initial string of digits, optional minus sign, and optional decimal point.</dd> 
<dt><b>-t</b>[<b><i>c</i></b>]</dt> 
<dd>Character <i>c</i> terminates the sort key in the <i>file</i>. By default, tab terminates the key. If <i>c</i> is missing the entire line comprises the key.</dd>
</dl>
<p>If no <i>file</i> is specified, <b>/lib/words</b> is assumed, with collating sequence <b>df</b>.</p> <h2>FILES</h2>
<p><b>/lib/words</b></p> <h2>SOURCE</h2>
<p><b>/src/cmd/look.c</b></p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sort/">sort</a></i>(1), <i><a href="/docs/linux/man/1-grep/">grep</a></i>(1)</p> <h2>DIAGNOSTICS</h2>
<p>The exit status is ``<b>not found</b>'' if no match is found, and ``<b>no dictionary</b>'' if <i>file</i> or the default dictionary cannot be opened.</p>
