---
title: "mixvm(1)"
name: "mixvm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mixvm/"
description: "mixvm – the MIX virtual machine simulator"
---

<p><code>mixvm</code> – the MIX virtual machine simulator</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mixvm</code></td> <td>[<code>-d</code> | <code>--dump</code>] [<code>-e</code> | <code>--emacs</code>] [<code>-q</code> | <code>--noinit</code>] [<code>-r</code> | <code>--run</code>] [<code>-t</code> | <code>--time</code>] [<var>MIX_FILE</var>]</td> </tr>
</table><table> <tr> <td><code>mixvm</code></td> <td>[<code>-h</code> | <code>--help</code>] [<code>-u</code> | <code>--usage</code>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>mixvm</code> utility is a text-mode simulator for the MIX virtual machine. The MIX is Donald Knuth's mythical computer, described in the first volume of The Art of Computer Programming, which is programmed using MIXAL, the MIX assembly language.</p> <h2>ENVIRONMENT</h2>
<p>The operation of the <code>mixvm</code> utility is not affected by its environment.</p> <h2>EXIT STATUS</h2>
<p>The <code>mixvm</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Run the MIX virtual machine in interactive mode:</p>

<p><code>mixvm</code></p>
<p>Load a MIXAL program and run it in the MIX virtual machine:</p>

<p><code>mixvm -r hello.mix</code></p> <h2>SEE ALSO</h2>
<p>gmixvm(1), mixasm(1), mixguile(1)</p> <h2>STANDARDS</h2>
<p>No standards documentation was harmed in the process of creating <code>mixvm</code>.</p> <h2>AUTHOR</h2>
<p>The <code>mixvm</code> utility was developed by Jose A. Ortega Ruiz, Pieter E. J. Pareit, Philip E. King, Michael Scholz and Sergey Poznyakoff. This manual page was written by Peter Pentchev ⟨roam@ringlet.net⟩ for the Debian Project.</p>
