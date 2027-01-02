---
title: "e_deduction_server(1)"
name: "e_deduction_server"
section: "1"
letter: "e"
url: "/docs/linux/man/1-e_deduction_server/"
description: "e_deduction_server – manual page for e_deduction_server 3.5.1 Countess Grey"
---

<p>e_deduction_server – manual page for e_deduction_server 3.5.1 Countess Grey</p> <h2>SYNOPSIS</h2>
<pre><code>e_deduction_server -p &lt;port&gt; [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>e_deduction_server 3.5.1 &quot;Countess Grey&quot;</p>
<p>The E deduction server offers deduction services based on local or uploaded axiom sets via network. See README.server.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p><b>--help</b></p>
<dl> 
 
<dd>Print a short description of program usage and options.</dd>
</dl>
<p><b>-V</b></p>
<p><b>--version</b></p>
<dl> 
 
<dd>Print the version number of the prover. Please include this with all bug reports (if any).</dd>
</dl>
<p><b>-v</b></p>
<p><b>--verbose[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Verbose comments on the progress of the program. This differs from the output level (below) in that technical information is printed to stderr, while the output level determines which logical manipulations of the clauses are printed to stdout. The short form or the long form without the optional argument is equivalent to <b>--verbose</b>=<i>1</i>.</dd>
</dl>
<p><b>-p</b> &lt;arg&gt;</p>
<p><b>--port=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>The port on which the server will receive connections. Only effective when interactive mode is on. If not given stdin/stdout will be used.</dd>
</dl>
<p><b>-s</b></p>
<p><b>--silent</b></p>
<dl> 
 
<dd>Equivalent to <b>--output-level</b>=<i>0</i>.</dd>
</dl>
<p><b>-l</b> &lt;arg&gt;</p>
<p><b>--output-level=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Select an output level, greater values imply more verbose output. Level 0 produces nearly no output, level 1 will output each clause as it is processed, level 2 will output generating inferences, level 3 will give a full protocol including rewrite steps and level 4 will include some internal clause renamings. Levels &gt;= 2 also imply PCL2 or TSTP formats (which can be post-processed with suitable tools).</dd>
</dl>
<p><b>-w</b> &lt;arg&gt;</p>
<p><b>--wtc-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the global wall-clock limit for each batch (if any).</dd>
</dl>
<p><b>-L</b> &lt;arg&gt;</p>
<p><b>--lib=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the axioms library directory of the server.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;schulz@eprover.org&gt;. Please include the following, if possible:</p>
<p>* The version of the package as reported by <b>eprover --version</b>.</p>
<p>* The operating system and version.</p>
<p>* The exact command line that leads to the unexpected behaviour.</p>
<p>* A description of what you expected and what actually happened.</p>
<p>* If possible all input files necessary to reproduce the bug.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2026 by Stephan Schulz, schulz@eprover.org, and the E contributors (see DOC/CONTRIBUTORS).</p>
<p>This program is a part of the distribution of the equational theorem prover E. You can find the latest version of the E distribution as well as additional information at http://www.eprover.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program (it should be contained in the top level directory of the distribution in the file COPYING); if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
<p>We welcome bug reports and even reasonable questions. If the prover behaves in an unexpected way, please include the following information:</p>
<p>- What did you observe? - What did you expect? - The output of `eprover <b>--version</b>` - The full commandline that lead to the unexpected behaviour - The input file(s) that lead to the unexpected behaviour</p>
<p>Most bug reports should be send to &lt;schulz@eprover.org&gt;. Bug reports with respect to the HO-version should be send to or at least copied to &lt;jasmin.blanchette@gmail.com&gt;. Please remember that this is an unpaid volunteer service.</p>
<p>The original copyright holder can be contacted via email or as</p>
<p>Stephan Schulz DHBW Stuttgart Fakultaet Technik Informatik Lerchenstrasse 1 70174 Stuttgart Germany</p>
