---
title: "gmixvm(1)"
name: "gmixvm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmixvm/"
description: "gmixvm – a GUI to the MIX virtual machine simulator"
---

<p><code>gmixvm</code> – a GUI to the MIX virtual machine simulator</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gmixvm</code></td> <td>[<code>-q</code> | <code>--noinit</code>]</td> </tr>
</table><table> <tr> <td><code>gmixvm</code></td> <td>[<code>-h</code> | <code>--help</code>] [<code>-u</code> | <code>--usage</code>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>gmixvm</code> utility is a graphical simulator for the MIX virtual machine. The MIX is Donald Knuth's mythical computer, described in the first volume of The Art of Computer Programming, which is programmed using MIXAL, the MIX assembly language.</p> <h2>ENVIRONMENT</h2>
<p>The operation of the <code>gmixvm</code> utility is not affected by its environment.</p> <h2>EXIT STATUS</h2>
<p>The <code>gmixvm</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Run the MIX virtual machine in interactive mode:</p>

<p><code>gmixvm</code></p> <h2>SEE ALSO</h2>
<p>mixasm(1), mixguile(1), mixvm(1)</p> <h2>STANDARDS</h2>
<p>No standards documentation was harmed in the process of creating <code>gmixvm</code>.</p> <h2>AUTHOR</h2>
<p>The <code>gmixvm</code> utility was developed by Jose A. Ortega Ruiz, Pieter E. J. Pareit, Philip E. King, Michael Scholz and Sergey Poznyakoff. This manual page was written by Peter Pentchev ⟨roam@ringlet.net⟩ for the Debian Project.</p>
