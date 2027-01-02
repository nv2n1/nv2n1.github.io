---
title: "ilink(1)"
name: "ilink"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ilink/"
description: "ilink – GEMINI optimization procedure to find a locally optimal value of the theta vector of recombination fractions"
---

<p>ilink – GEMINI optimization procedure to find a locally optimal value of the theta vector of recombination fractions</p> <h2>SYNOPSIS</h2>
<pre><code>ilink [options] ipedfile.dat pedfile.dat</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ilink</b> command. In fact this is a very raw intend to provide a manpage because the Debian GNU/Linux distribution requires each program to have a manpage. Any enhancement would be greatly apreciated.</p>
<p><b>ilink</b> is part of the <b>fastlink</b> software package.</p>
<p>ILINK uses the GEMINI optimization procedure to find a locally optimal value of the theta vector of recombination fractions. If you use the default scripts produced by lcp, your initial guess for theta is .1 in every dimension. GEMINI evaluates each theta by its likelihood, seeking to find theta vectors that have a higher pedigree likelihood.</p>
<p>The GEMINI procedure has multiple iterations. Each iteration corresponds to one line of output. Each iteration includes multiple likelihood function evaluations. Each iteration has two phases. In Phase I GEMINI seeks to improve the current best theta. In Phase II, GEMINI estimates the gradient of the likelihood with respect to the current best theta vector. In the first iteration, Phase I only evaluates the likelihood at the initial candidate theta.</p>
<p>When ILINK prints out a line such as: maxcensor can be reduced to -32767, it has completed the first likelihood function evaluation. On long runs, this fact can be used to estimate running time. A reasonable rough estimate for the number of function evaluations is 10*(number of dimensions of theta vector). The number of dimensions of the theta vector is one fewer than the number of loci in most cases. If maletheta and femaletheta are allowed to differ (sexdif is set to 1), then the number of dimensions doubles to 2 * (number of loci - 1). Estimating other parameters (with fitmodel set to true) can also increase the number of dimensions.</p>
<p>To learn more about <b>ilink</b> it might be useful to read the file <i>/usr/share/doc/fastlink/README.ILINK</i> if you have a Debian GNU/Linux system.</p>
 <h2>OPTIONS</h2>
<p>There might be options but I did not found any information about them. Please foreward any information about them to &lt;tille@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p>linkmap(1), lodscore(1), mlink(1), unknown(1).</p> <h2>Word-Wide-Web:</h2>
<p>http://www.ncbi.nlm.nih.gov/CBBResearch/Schaffer/fastlink.html</p> <h2>AUTHOR:</h2>
<p><i>Alejandro Schaeffer</i> &lt;schaffer@helix.nih.gov&gt; and others</p>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
