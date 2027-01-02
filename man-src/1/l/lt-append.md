---
title: "lt-append(1)"
name: "lt-append"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lt-append/"
description: "lt-append – combine two compiled dictionary transducers"
---

<p><code>lt-append</code> – combine two compiled dictionary transducers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lt-append</code></td> <td><var>input_a</var> <var>input_b</var> <var>output</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lt-append</code> will combine two compiled dictionaries as if they had been compiled from one big XML file, keeping sections separate. If <var>input_a</var> has sections “main” and “final” and <var>input_b</var> has section “regex” then <var>output</var> will have sections “main”, “final” and “regex” (there is no cross-section minimisation, so internally there is no union, but the behaviour of running the transducer will be as if we had done the union).</p> <h2>FILES</h2>
<dl> 
<dt><var>input_transducer_a</var></dt> 
<dd>The first input binary (a finite state transducer).</dd> 
<dt><var>input_transducer_b</var></dt> 
<dd>The second input binary (a finite state transducer).</dd> 
<dt><var>output_transducer</var></dt> 
<dd>The output binary with the combination of inputs (a finite state transducer).</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), lt-comp(1), lt-expand(1), lt-print(1), lt-proc(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 2022 Apertium. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
