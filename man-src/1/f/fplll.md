---
title: "fplll(1)"
name: "fplll"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fplll/"
description: "fplll – fplll applies LLL, BKZ or SVP on a given set of row vectors (either from stdin or in a file given as parameter)"
---

<p>fplll – fplll applies LLL, BKZ or SVP on a given set of row vectors (either from stdin or in a file given as parameter)</p> <h2>SYNOPSIS</h2>
<pre><code>fplll [options] [file]</code></pre><h2>DESCRIPTION</h2>
<p>See /usr/share/doc/libfplll-dev/README.md.gz from the libfplll-dev package for more details.</p> <h3>List of options:</h3>
<p><b>-a</b> [lll|bkz|hkz|svp|sdb|sld|cvp|hlll]</p>
<dl> 
 
<dd>lll = LLL-reduce the input matrix (default) <p>bkz = BKZ-reduce the input matrix</p> <p>hkz = HKZ-reduce the input matrix</p> <p>svp = compute a shortest non-zero vector of the lattice</p> <p>sdb = reduce the input matrix using the self dual BKZ variant</p> <p>sld = slide reduce the input matrix</p> <p>cvp = compute the vector in the input lattice closest to an input vector</p> <p>hlll = HLLL-reduce the input matrix</p> </dd>
</dl>
<p><b>-v</b></p>
<dl> 
 
<dd>Enable verbose mode</dd>
</dl>
<p><b>-nolll</b></p>
<dl> 
 
<dd>Does not apply the initial LLL-reduction (for bkz, hkz and svp)</dd>
</dl>
<p><b>-c</b> &lt;c&gt; (default: 0.1)</p>
<dl> 
 
<dd>An arbitrary double constant &gt; 0 for HLLL</dd>
</dl>
<p><b>-r</b> &lt;size&gt;</p>
<dl> 
 
<dd>Was the number of rows (ignored)</dd>
</dl>
<p><b>-d</b> &lt;delta&gt; (default: 0.99) <b>-delta</b> &lt;delta&gt; (default: 0.99)</p>
<p><b>-e</b> &lt;eta&gt; (default: 0.51) <b>-eta</b> &lt;eta&gt; (default: 0.51)</p>
<p><b>-t</b> &lt;theta&gt; (default: 0.001) <b>-theta</b> &lt;theta&gt; (default: 0.001)</p>
<p><b>-l</b> &lt;lovasz&gt;</p>
<dl> 
 
<dd>If not zero, use Lovasz's condition, otherwise Siegel's</dd>
</dl>
<p><b>-f</b> [mpfr|dd|qd|dpe|double|longdouble]</p>
<dl> 
 
<dd>Floating-point type in LLL</dd>
</dl>
<p><b>-p</b> &lt;precision&gt;</p>
<dl> 
 
<dd>Floating-point precision (only with <b>-f</b> mpfr)</dd>
</dl>
<p><b>-z</b> [mpz|int|long|double]</p>
<dl> 
 
<dd>Integer type in LLL (default: mpz ; long is the same as int)</dd>
</dl>
<p><b>-m</b> [wrapper|fast|heuristic|proved]</p>
<dl> 
 
<dd>LLL version (default: wrapper)</dd>
</dl>
<p><b>-y</b></p>
<dl> 
 
<dd>Enable early reduction</dd>
</dl>
<p><b>-b</b> &lt;blocksize&gt;</p>
<dl> 
 
<dd>Size of BKZ blocks</dd>
</dl>
<p><b>-bkzmaxloops</b> &lt;loops&gt;</p>
<dl> 
 
<dd>Maximum number of full loop iterations</dd>
</dl>
<p><b>-bkzmaxtime</b> &lt;seconds&gt;</p>
<dl> 
 
<dd>Stops after &lt;seconds&gt; seconds.</dd>
</dl>
<p><b>-bkzautoabort</b></p>
<dl> 
 
<dd>Stops when the average slope does not decrease fast enough</dd>
</dl>
<p><b>-s</b> &lt;filename.json&gt;</p>
<dl> 
 
<dd>Load BKZ strategies from filename</dd>
</dl>
<p><b>-bkzghbound</b> &lt;factor&gt;</p>
<dl> 
 
<dd>Multiplies the Gaussian heuristic by &lt;factor&gt; (of float type)</dd>
</dl>
<p><b>-bkzboundedlll</b></p>
<dl> 
 
<dd>Restricts the LLL call</dd>
</dl>
<p><b>-bkzdumpgso</b> &lt;file_name&gt;</p>
<dl> 
 
<dd>Dumps the log of the Gram-Schmidt vectors in specified file</dd>
</dl>
<p><b>-of</b> [b|c|s|t|u|v|bk|uk|vk]</p>
<dl> 
 
<dd>Output formats.</dd>
</dl>
