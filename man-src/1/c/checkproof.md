---
title: "checkproof(1)"
name: "checkproof"
section: "1"
letter: "c"
url: "/docs/linux/man/1-checkproof/"
description: "checkproof – manual page for checkproof 3.5.1"
---

<p>checkproof – manual page for checkproof 3.5.1</p> <h2>SYNOPSIS</h2>
<pre><code>checkproof [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>checkproof 3.5.1</p>
<p>Read an UPCL2 protocol and verify the inferences using one of a varity of external provers.</p>
<p>This is a _very_ experimental program. Passing checkproof does indicate that all inferences in an UPCL2 protocol are correct (i.e. that the conclusion is logically implied by the premisses) - that is, if you believe that the transformation process and the used prover are correct. However, checkproof will e.g. gladly show that the empty proof protocol does not contain any buggy steps.</p>
<p>If a proof protocol fails to pass this test, the proof may still be correct. Due to e.g. incomplete strategies (this applies in particular to Otter), build-in limits (Otter), and bugs in the prover (potentially all systems, but observed in SPASS 0.55), a prover might fail to verify a correct step. Moreover, due to the different strategies, calculi, and in particular different term orderings chosen by the systems, a single UPCL2 inference may result in a proof problem that is very hard to verify for other provers. However, if a proof step is rejected by more than one system, you should probably look at this step in detail.</p>
<p>Options</p>
<p><b>-h</b></p>
<p><b>--help</b></p>
<dl> 
 
<dd>Print a short description of program usage and options.</dd>
</dl>
<p><b>--version</b></p>
<dl> 
 
<dd>Print the version number of the program.</dd>
</dl>
<p><b>-v</b></p>
<p><b>--verbose[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Verbose comments on the progress of the program. The short form or the long form without the optional argument is equivalent to <b>--verbose</b>=<i>1</i>.</dd>
</dl>
<p><b>-o</b> &lt;arg&gt;</p>
<p><b>--output-file=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Redirect output into the named file.</dd>
</dl>
<p><b>-s</b></p>
<p><b>--silent</b></p>
<dl> 
 
<dd>Equivalent to <b>--output-level</b>=<i>0</i>.</dd>
</dl>
<p><b>-l</b> &lt;arg&gt;</p>
<p><b>--output-level=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Select an output level, greater values imply more verbose output. At the moment, level 0 only prints the result, level 1 prints inference steps as they are verified, level 2 prints prover commands issued, and level 3 prints all prover output (which may be very little)</dd>
</dl>
<p><b>-p</b> &lt;arg&gt;</p>
<p><b>--prover-type=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the type of the prover to use for proof verification. Determines problem syntax, options, and check for success. Supported options at are 'E' (the default),'Otter' 'SPASS', and 'scheme-setheo' (not yet implemented). SPASS support is only tested with SPASS 0.55 and may fail if the problem contains identifiers reserved by SPASS. There have been some supple syntax changes, so more recent SPASS versions will probably fail as well.</dd>
</dl>
<p><b>-x</b> &lt;arg&gt;</p>
<p><b>--executable=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Give the name under which the prover can be called. If no executable is given, checkproof will guess a name based on the type of the prover. This guess may be way off!</dd>
</dl>
<p><b>-t</b> &lt;arg&gt;</p>
<p><b>--prover-cpu-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Limit the CPU time prover may spend on a single step. Default is 10 seconds.</dd>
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
