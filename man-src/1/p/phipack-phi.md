---
title: "phipack-phi(1)"
name: "phipack-phi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phipack-phi/"
description: "phipack-phi – PHI test and other tests of recombination"
---

<p>phipack-phi – PHI test and other tests of recombination</p> <h2>SYNOPSIS</h2>
<pre><code>Phi [-f|-s|-r] Filename [-t] AlignmentType</code></pre><h2>DESCRIPTION</h2>
<p>Input file not specified!!! (use <b>-f</b>|-r|-s)</p>
<dl> 
 
<dd>[-p [#]] [-o] [-v] [-g [#]] [-b [#]]</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-f</b>: Filename = FASTA format</p>
<p><b>-s</b>: Filename = Strict phylip file</p>
<p><b>-r</b>: Filename = Relaxed phylip file</p>
<dl> 
<dt><b>-t</b>: AlignmentType = D|A|O where D=DNA</dt> 
<dd>A=AA and O=OTHER [default DNA]</dd>
</dl>
<p><b>-p</b>: [#] = PHI permutation test [default = FALSE, #=1000]</p>
<p><b>-w</b>: # = Change default window size [default w = 100]</p>
<p><b>-o</b>: Report other statistics (NSS and Max Chi^2) [default = FALSE]</p>
<p><b>-v</b>: Verbose [default = FALSE]</p>
<p><b>-g</b>: [i] = Print color (scaled) incompatibility matrix (graph.ppm)</p>
<dl> 
 
<dd>i - Image only (no ticks...) [default = FALSE]</dd>
</dl>
