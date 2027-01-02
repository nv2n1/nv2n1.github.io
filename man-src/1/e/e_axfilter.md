---
title: "e_axfilter(1)"
name: "e_axfilter"
section: "1"
letter: "e"
url: "/docs/linux/man/1-e_axfilter/"
description: "e_axfilter – manual page for e_axfilter 3.5.1 Countess Grey"
---

<p>e_axfilter – manual page for e_axfilter 3.5.1 Countess Grey</p> <h2>SYNOPSIS</h2>
<pre><code>e_axfilter [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>e_axfilter 3.5.1 &quot;Countess Grey&quot;</p>
<p>This program applies SinE-like goal-directed filters to a problem specification (a set of clauses and/or formulas) to generate reduced problem specifications that are easier to handle for a theorem prover, but still are likely to contain all the axioms necessary for a proof (if one exists).</p>
<p>In default mode, the program reads a problem specification and an (optional) filter specification, and produces one reduced output file for each filter given. Note that while all standard input formats (LOP, TPTP-2 and TPTP-3 are supported, output is only and automatically in TPTP-3. Also note that unlike most of the other tools in the E distribution, this program does not support pipe-based input and output, since it uses file names generated from the input file name and filter names to store the different result files</p> <h2>OPTIONS</h2>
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
 
<dd>Verbose comments on the progress of the program. This technical information is printed to stderr. The short form or the long form without the optional argument is equivalent to <b>--verbose</b>=<i>1</i>.</dd>
</dl>
<p><b>-o</b> &lt;arg&gt;</p>
<p><b>--output-file=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Redirect output into the named file (this affects only some output, as most is written to automatically generated files based on the input and filter names.</dd>
</dl>
<p><b>-s</b></p>
<p><b>--silent</b></p>
<dl> 
 
<dd>Equivalent to <b>--output-level</b>=<i>0</i>.</dd>
</dl>
<p><b>-l</b> &lt;arg&gt;</p>
<p><b>--output-level=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Select an output level, greater values imply more verbose output.</dd>
</dl>
<p><b>-f</b> &lt;arg&gt;</p>
<p><b>--filter=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Specify the filter definition file. If not set, the system will uses the built-in default.</dd>
</dl>
<p><b>-S</b></p>
<p><b>--seed-symbols[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Enable artificial seeding of the axiom selection process and determine which symbol classes should be used to generate different sets.The argument is a string of letters, each indicating one class of symbols to use. 'p' indicates predicate symbols, 'f' non-constant function symbols, and 'c' constants. Note that this will create potentially multiple output files for each activated symbols. The short form or the long form without the optional argument is equivalent to <b>--seed-symbols</b>=<i>p</i>.</dd>
</dl>
<p><b>--seeds=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Explicitly specify the symbols that should be used as seed symbols for axiom extraction. This overwrites <b>--seed-subsample</b> and <b>--seed-symbols</b>.</dd>
</dl>
<p><b>--seed-subsample[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Subsample from the set of eligible seed symbols. The argument is a one-character designator for the method ('m' uses the symbols that occur in the most input formulas, 'l' uses the symbols that occur in the least number of formulas, and 'r' samples randomly), followed by the number of symbols to select. The option without the optional argument is equivalent to <b>--seed-subsample</b>=<i>r1000</i>.</dd>
</dl>
<p><b>-m</b></p>
<p><b>--seed-method[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Specify how to select seed axioms when artificially seeding is used.The argument is a string of letters, each indicating one method to use. The letters are: 'l': use the syntactically largest axiom in which the seed symbol occurs. 'd': use the most diverse axiom in which the seed symbol occurs, i.e. the symbol with the largest set of different symbols. 'a': use all axioms in which the seed symbol occurs. For 'l' and 'd', if there are multiple candidates, use the first one.If the option is not set, 'a' is assumed. The short form or the long form without the optional argument is equivalent to <b>--seed-method</b>=<i>lda</i>.</dd>
</dl>
<p><b>-d</b></p>
<p><b>--dump-filter</b></p>
<dl> 
 
<dd>Print the filter definition in force.</dd>
</dl>
<p><b>--lop-in</b></p>
<dl> 
 
<dd>Set E-LOP as the input format. If no input format is selected by this or one of the following options, E will guess the input format based on the first token. It will almost always correctly recognize TPTP-3, but it may misidentify E-LOP files that use TPTP meta-identifiers as logical symbols.</dd>
</dl>
<p><b>--lop-format</b></p>
<dl> 
 
<dd>Equivalent to <b>--lop-in</b>.</dd>
</dl>
<p><b>--tptp-in</b></p>
<dl> 
 
<dd>Parse TPTP-2 format instead of E-LOP (but note that includes are handled according to TPTP-3 semantics).</dd>
</dl>
<p><b>--tptp-format</b></p>
<dl> 
 
<dd>Equivalent to <b>--tptp-in</b>.</dd>
</dl>
<p><b>--tptp2-in</b></p>
<dl> 
 
<dd>Synonymous with <b>--tptp-in</b>.</dd>
</dl>
<p><b>--tptp2-format</b></p>
<dl> 
 
<dd>Synonymous with <b>--tptp-in</b>.</dd>
</dl>
<p><b>--tstp-in</b></p>
<dl> 
 
<dd>Parse TPTP-3 format instead of E-LOP (Note that TPTP-3 syntax is still under development, and the version in E may not be fully conforming at all times. E works on all TPTP 6.3.0 FOF and CNF input files (including includes).</dd>
</dl>
<p><b>--tstp-format</b></p>
<dl> 
 
<dd>Equivalent to <b>--tstp-in</b>.</dd>
</dl>
<p><b>--tptp3-in</b></p>
<dl> 
 
<dd>Synonymous with <b>--tstp-in</b>.</dd>
</dl>
<p><b>--tptp3-format</b></p>
<dl> 
 
<dd>Synonymous with <b>--tstp-in</b>.</dd>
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
