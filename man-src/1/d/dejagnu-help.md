---
title: "dejagnu-help(1)"
name: "dejagnu-help"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dejagnu-help/"
description: "dejagnu help – display manual pages for DejaGnu auxiliary commands"
---

<p><code>dejagnu help</code> – display manual pages for DejaGnu auxiliary commands</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dejagnu help</code></td> <td>[<var>options...</var>] ⟨<var>command</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>dejagnu help</code> command displays long-form documentation for DejaGnu auxiliary commands.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Emit additional output describing the operation of <code>dejagnu help</code> itself.</dd> 
<dt><code>-w</code>, <code>--path</code></dt> 
<dd>This option is simply passed on to <code>man</code>.</dd> 
<dt><code>-W</code></dt> 
<dd>This option is simply passed on to <code>man</code>.</dd>
</dl> <h2>FILES</h2>
<p>The <code>dejagnu help</code> command checks for man pages in a doc/ directory next to the commands/ directory where this script is located. If the page is found there, a full file name is given to <code>man</code>. Otherwise, only the command name is given and the search described in <a href="/docs/linux/man/1-man/">man</a>(1) is performed.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-man/">man</a>(1)</p> <h2>AUTHORS</h2>
<p>Jacob Bachmeyer</p> <h2>BUGS</h2>
<p>Currently only supports man pages.</p>
