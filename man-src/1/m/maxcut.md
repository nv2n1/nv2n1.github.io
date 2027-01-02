---
title: "maxcut(1)"
name: "maxcut"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maxcut/"
description: "dsdp5 – semidefinite program solver"
---

<p>dsdp5 – semidefinite program solver</p> <h2>SYNOPSIS</h2>
<pre><code>dsdp5 [options] filename
maxcut [options] filename
theta filename</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>dsdp5,</b> <b>theta</b> and <b>maxcut</b> commands.</p>
<p><b>dsdp5</b> -- interface to solve general semi-definite programs <br/> <b>maxcut</b> -- solves a SDP relaxation of the maximum cut problem <br/> <b>theta</b> -- solves the Lovasz thetha problem</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see <b>/usr/share/doc/dsdp-doc.</b></p>
<dl> 
<dt><b>-help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-print</b></dt> 
<dd>print information at each k iteration (default 10)</dd> 
<dt><b>-save</b></dt> 
<dd>filename of solution file in SDPA format</dd> 
<dt><b>-fout</b></dt> 
<dd>filename to print standard monitor to a file</dd> 
<dt><b>-y0</b></dt> 
<dd>filename for initial solution file</dd> 
<dt><b>-benchmark</b></dt> 
<dd>filename to file containing names of SDPA files</dd> 
<dt><b>-directory</b></dt> 
<dd>path to directory containing benchmark SDPA files</dd> 
<dt><b>-suffix</b></dt> 
<dd>suffix to add to each benchmark problem name</dd> 
<dt><b>-dloginfo</b></dt> 
<dd>print more information for higher numbers (default 0)</dd> 
<dt><b>-dlogsummary</b></dt> 
<dd>print timing information (default 1 - enabled)</dd> 
<dt><b>-gaptol</b></dt> 
<dd>gap tolerance parameter, stop when relative duality gap less than this gap (default 1e-6)</dd> 
<dt><b>-r0</b></dt> 
<dd>if nonnegative, initialize S by adding this multiple of the identity matrix (default -1)</dd> 
<dt><b>-penalty</b></dt> 
<dd>penalize dual infeasibility (default 1e10)</dd> 
<dt><b>-boundy</b></dt> 
<dd>bound for variables y (default 1e7)</dd> 
<dt><b>-maxit</b></dt> 
<dd>set maximum iterates (default 200)</dd> 
<dt><b>-zbar</b></dt> 
<dd>Upper bound for dual solution (default 1e10)</dd> 
<dt><b>-mu0</b></dt> 
<dd>if positive, set initial barrier parameter (default -1)</dd> 
<dt><b>-rho</b></dt> 
<dd>Potential parameter as multiple of dimension (default 3)</dd> 
<dt><b>-drho</b></dt> 
<dd>Use dynamic rho strategy (default 1)</dd> 
<dt><b>-pnormtol</b></dt> 
<dd>stop only if pnorm less than (default 1e30)</dd> 
<dt><b>-reuse</b></dt> 
<dd>Reuse the Schur Matrix this many times (default 4)</dd> 
<dt><b>-dobjmin</b></dt> 
<dd>apply a known lower bound for the objective at solution as a constraint.</dd> 
<dt><b>-bigM</b></dt> 
<dd>if positive, modify algorithm to make dual infeasibility positive with a large associated cost (default 0)</dd> 
<dt><b>-dloginfo</b></dt> 
<dd>print more information for higher numbers (default 0)</dd> 
<dt><b>-params</b></dt> 
<dd>filename to read selected options from a file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>glpsol</b>(1),</p>
<dl> 
<dt>The programs are documented fully in the accompanying .pdf and html documentation</dt> 
<dd>which can be found in <b>/usr/share/doc/dsdp-doc</b> if the dsdp-doc package is installed.</dd>
</dl> <h2>AUTHOR</h2>
<p>dsdp was written by Steven J. Benson &lt;benson@mcs.anl.gov&gt; and Yinyu Ye &lt;yinyu-ye@stanford.edu&gt;</p>
<p>This manual page was written by Soeren Sonnenburg &lt;sonne@debian.org&gt;, for the Debian project (but may be used by others).</p>
