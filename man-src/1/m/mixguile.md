---
title: "mixguile(1)"
name: "mixguile"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mixguile/"
description: "mixguile – Guile interface to the MIX virtual machine simulator"
---

<p><code>mixguile</code> – Guile interface to the MIX virtual machine simulator</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mixguile</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>mixguile</code> utility is a Guile shell containing a simulator for the MIX virtual machine. The MIX is Donald Knuth's mythical computer, described in the first volume of The Art of Computer Programming, which is programmed using MIXAL, the MIX assembly language.</p> <h2>ENVIRONMENT</h2>
<p>The operation of the <code>mixguile</code> utility is not affected by its environment.</p> <h2>EXIT STATUS</h2>
<p>The <code>mixguile</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Run the MIX virtual machine under a Guile shell:</p>

<p><code>mixguile</code></p> <h2>SEE ALSO</h2>
<p>gmixvm(1), mixasm(1), mixvm(1)</p> <h2>STANDARDS</h2>
<p>No standards documentation was harmed in the process of creating <code>mixguile</code>.</p> <h2>AUTHOR</h2>
<p>The <code>mixguile</code> utility was developed by Jose A. Ortega Ruiz, Pieter E. J. Pareit, Philip E. King, Michael Scholz and Sergey Poznyakoff. This manual page was written by Peter Pentchev ⟨roam@ringlet.net⟩ for the Debian Project.</p>
