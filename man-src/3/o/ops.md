---
title: "ops(3)"
name: "ops"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ops/"
description: "ops – Perl pragma to restrict unsafe operations when compiling"
---

<p>ops – Perl pragma to restrict unsafe operations when compiling</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -Mops=:default ...    # only allow reasonably safe operations
  perl -M-ops=system ...     # disable the 'system' opcode</code></pre><h2>DESCRIPTION</h2>
<p>Since the &quot;ops&quot; pragma currently has an irreversible global effect, it is only of significant practical use with the &quot;-M&quot; option on the command line.</p>
<p>See the Opcode module for information about opcodes, optags, opmasks and important information about safety.</p> <h2>SEE ALSO</h2>
<p>Opcode, Safe, perlrun</p>
