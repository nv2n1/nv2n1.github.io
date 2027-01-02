---
title: "mixasm(1)"
name: "mixasm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mixasm/"
description: "mixasm – the MIX virtual machine assembler"
---

<p><code>mixasm</code> – the MIX virtual machine assembler</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mixasm</code></td> <td>[<code>-n</code> | <code>--ndebug</code>] [<code>-l</code> | <code>--list</code> <var>list-file</var>] [<code>-o</code> | <code>--output</code> <var>output-file</var>] <var>MIX_FILE</var></td> </tr>
</table><table> <tr> <td><code>mixasm</code></td> <td>[<code>-h</code> | <code>--help</code>] [<code>-u</code> | <code>--usage</code>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>mixasm</code> utility is an assembler for the MIX virtual machine. The MIX is Donald Knuth's mythical computer, described in the first volume of The Art of Computer Programming, which is programmed using MIXAL, the MIX assembly language.</p> <h2>ENVIRONMENT</h2>
<p>The operation of the <code>mixasm</code> utility is not affected by its environment.</p> <h2>EXIT STATUS</h2>
<p>The <code>mixasm</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Compile a MIX assembly language file:</p>

<p><code>mixasm primes.mixal</code></p>
<p>Load a MIXAL program and run it in the MIX virtual machine:</p>

<p><code>mixvm -r hello.mix</code></p> <h2>SEE ALSO</h2>
<p>gmixvm(1), mixguile(1), mixvm(1)</p> <h2>STANDARDS</h2>
<p>No standards documentation was harmed in the process of creating <code>mixasm</code>.</p> <h2>AUTHOR</h2>
<p>The <code>mixasm</code> utility was developed by Jose A. Ortega Ruiz, Pieter E. J. Pareit, Philip E. King, Michael Scholz and Sergey Poznyakoff. This manual page was written by Peter Pentchev ⟨roam@ringlet.net⟩ for the Debian Project.</p>
