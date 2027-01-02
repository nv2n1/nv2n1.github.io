---
title: "ripser-coeff(1)"
name: "ripser-coeff"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ripser-coeff/"
description: "ripser-coeff – fast computation of persistent homology of flag complexes, with coefficients in chosen field"
---

<p>ripser-coeff – fast computation of persistent homology of flag complexes, with coefficients in chosen field</p> <h2>SYNOPSIS</h2>
<pre><code>ripser-coeff [options...] [filename]</code></pre><h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show help message and quit.</p>
<p><b>--format</b> &lt;format&gt;</p>
<p>Use the specified file format for the input. Options are:</p><ul> <li>lower-distance (lower triangular distance matrix; default)</li> <li>upper-distance (upper triangular distance matrix)</li> <li>distance (full distance matrix)</li> <li>point-cloud (point cloud in Euclidean space)</li> <li>dipha (distance matrix in DIPHA file format)</li> <li>sparse (sparse distance matrix in sparse triplet format)</li> <li>binary (lower triangular distance matrix in binary format)</li>
</ul> <p><b>--dim</b> &lt;k&gt;</p>
<p>Compute persistent homology up to dimension k</p><p><b>--threshold &lt;t&gt;</b></p><p>Compute Rips complexes up to diameter t</p><p><b>--modulus &lt;p&gt;</b></p><p>Compute homology with coefficients in the prime field Z/pZ</p><p><b>--ratio &lt;r&gt;</b></p><p>Only show persistence pairs with death/birth ratio &gt; r</p> <h2>SEE ALSO</h2>
<p><b>ripser</b>(1)</p>
