---
title: "phipack-profile(1)"
name: "phipack-profile"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phipack-profile/"
description: "phipack-profile – PHI test and other tests of recombination"
---

<p>phipack-profile – PHI test and other tests of recombination</p> <h2>SYNOPSIS</h2>
<pre><code>Phi [-f|-s|-r] Filename [-t] AlignmentType</code></pre><h2>DESCRIPTION</h2>
<p>Input file not specified!!! (use <b>-f</b>|-r|-s)</p>
<dl> 
 
<dd>[-w #] [-k #] [- v] [-n #] [-m #]</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-f</b>: Filename = FASTA format</p>
<p><b>-s</b>: Filename = Strict phylip file</p>
<p><b>-r</b>: Filename = Relaxed phylip file</p>
<dl> 
<dt><b>-t</b>: AlignmentType = D|A|O where D=DNA</dt> 
<dd>A=AA and O=OTHER [default DNA]</dd>
</dl>
<p><b>-w</b>: # = Change default window size for PHI [default w = 100]</p>
<p><b>-v</b>: Verbose [default = FALSE]</p>
<p><b>-n</b>: # = Change scanning size for regions to test [default n = 1000]</p>
<p><b>-m</b>: # = Step size for profile method [default m = 25]</p>
