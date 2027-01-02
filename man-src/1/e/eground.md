---
title: "eground(1)"
name: "eground"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eground/"
description: "eground – manual page for eground 3.5.1"
---

<p>eground – manual page for eground 3.5.1</p> <h2>SYNOPSIS</h2>
<pre><code>eground [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>eground 3.5.1</p>
<p>Read a set of clauses and determine if it can be grounded (i.e. is either already ground or has no non-constant function symbols). If this is the case, print sufficiently many ground instances of the clauses to guarantee that a ground refutation can be found for unsatisfiable clause sets.</p>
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
 
<dd>Verbose comments on the progress of the program by printing technical information to stderr. The short form or the long form without the optional argument is equivalent to <b>--verbose</b>=<i>1</i>.</dd>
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
 
<dd>Select an output level, greater values imply more verbose output. Level 0 produces nearly no output except for the final clauses, level 1 produces minimal additional output. Higher levels are without meaning in eground (I think).</dd>
</dl>
<p><b>--print-statistics</b></p>
<dl> 
 
<dd>Print a short statistical summary of clauses read and generated.</dd>
</dl>
<p><b>-R</b></p>
<p><b>--resources-info</b></p>
<dl> 
 
<dd>Give some information about the resources used by the system. You will usually get CPU time information. On systems returning more information with the rusage() system call, you will also get information about memory consumption.</dd>
</dl>
<p><b>--suppress-result</b></p>
<dl> 
 
<dd>Suppress actual printing of the result, just give a short message about success. Useful mainly for test runs.</dd>
</dl>
<p><b>--lop-in</b></p>
<dl> 
 
<dd>Set E-LOP as the input format. If no input format is selected by this or one of the following options, E will guess the input format based on the first token. It will almost always correctly recognize TPTP-3, but it may misidentify E-LOP files that use TPTP meta-identifiers as logical symbols.</dd>
</dl>
<p><b>--tptp-in</b></p>
<dl> 
 
<dd>Parse TPTP-2 format instead of E-LOP (except includes, which are handles as in TPTP-3, as TPTP-2 include syntax is considered harmful).</dd>
</dl>
<p><b>--tptp-out</b></p>
<dl> 
 
<dd>Print TPTP-2 format instead of E-LOP.</dd>
</dl>
<p><b>--tptp-format</b></p>
<dl> 
 
<dd>Equivalent to <b>--tptp-in</b> and <b>--tptp-out</b>.</dd>
</dl>
<p><b>--tptp2-in</b></p>
<dl> 
 
<dd>Synonymous with <b>--tptp-in</b>.</dd>
</dl>
<p><b>--tptp2-out</b></p>
<dl> 
 
<dd>Synonymous with <b>--tptp-out</b>.</dd>
</dl>
<p><b>--tptp2-format</b></p>
<dl> 
 
<dd>Synonymous with <b>--tptp-format</b>.</dd>
</dl>
<p><b>--tstp-in</b></p>
<dl> 
 
<dd>Parse TPTP-3 format instead of E-LOP (Note that TPTP-3 syntax is still under development, and the version implemented may not be fully conformant at all times. It works on all TPTP 3.0.1 input files (including includes).</dd>
</dl>
<p><b>--tstp-out</b></p>
<dl> 
 
<dd>Print output clauses in TPTP-3 syntax.</dd>
</dl>
<p><b>--tstp-format</b></p>
<dl> 
 
<dd>Equivalent to <b>--tstp-in</b> and <b>--tstp-out</b>.</dd>
</dl>
<p><b>--tptp3-in</b></p>
<dl> 
 
<dd>Synonymous with <b>--tstp-in</b>.</dd>
</dl>
<p><b>--tptp3-out</b></p>
<dl> 
 
<dd>Synonymous with <b>--tstp-out</b>.</dd>
</dl>
<p><b>--tptp3-format</b></p>
<dl> 
 
<dd>Synonymous with <b>--tstp-format</b>.</dd>
</dl>
<p><b>-d</b></p>
<p><b>--dimacs</b></p>
<dl> 
 
<dd>Print output in the DIMACS format suitable for many propositional provers.</dd>
</dl>
<p><b>--definitional-cnf[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Tune the clausification algorithm to introduces definitions for subformulae to avoid exponential blow-up. The optional argument is a fudge factor that determines when definitions are introduced. 0 disables definitions completely. The default works well. The option without the optional argument is equivalent to <b>--definitional-cnf</b>=<i>24</i>.</dd>
</dl>
<p><b>--miniscope-limit[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set the limit of variables to miniscope per input formula. The build-in default is 1000. Only applies to the new (default) clausification algorithm The option without the optional argument is equivalent to <b>--miniscope-limit</b>=<i>2147483648</i>.</dd>
</dl>
<p><b>--split-tries[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Determine the number of tries for splitting. If 0, no splitting is performed. If 1, only variable-disjoint splits are done. Otherwise, up to the desired number of variable permutations is tried to find a splitting subset. The option without the optional argument is equivalent to <b>--split-tries</b>=<i>1</i>.</dd>
</dl>
<p><b>-U</b></p>
<p><b>--no-unit-subsumption</b></p>
<dl> 
 
<dd>Do not check if clauses are subsumed by previously encountered unit clauses.</dd>
</dl>
<p><b>-r</b></p>
<p><b>--no-unit-resolution</b></p>
<dl> 
 
<dd>Do not perform forward-unit-resolution on new clauses.</dd>
</dl>
<p><b>-t</b></p>
<p><b>--no-tautology-detection</b></p>
<dl> 
 
<dd>Do not perform tautology deletion on new clauses.</dd>
</dl>
<p><b>-m</b> &lt;arg&gt;</p>
<p><b>--memory-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Limit the memory the system may use. The argument is the allowed amount of memory in MB. This option may not work everywhere, due to broken and/or strange behaviour of setrlimit() in some UNIX implementations. It does work under all tested versions of Solaris and GNU/Linux.</dd>
</dl>
<p><b>--cpu-limit[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Limit the cpu time the program should run. The optional argument is the CPU time in seconds. The program will terminate immediately after reaching the time limit, regardless of internal state. This option may not work everywhere, due to broken and/or strange behaviour of setrlimit() in some UNIX implementations. It does work under all tested versions of Solaris, HP-UX and GNU/Linux. As a side effect, this option will inhibit core file writing. The option without the optional argument is equivalent to <b>--cpu-limit</b>=<i>300</i>.</dd>
</dl>
<p><b>--soft-cpu-limit[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Limit the cpu time spend in grounding. After the time expires, the prover will print an partial system. The option without the optional argument is equivalent to <b>--soft-cpu-limit</b>=<i>310</i>.</dd>
</dl>
<p><b>-i</b></p>
<p><b>--add-one-instance</b></p>
<dl> 
 
<dd>If the grounding procedure runs out of time or memory, try to add at least one instance of each clause to the set. This might fail for really large clause sets, since the reserve memory kept for this purpose may be insufficient.</dd>
</dl>
<p><b>-g</b> &lt;arg&gt;</p>
<p><b>--give-up=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Give up early if the problem is unlikely to be reasonably small. If run without constraints, the program will give up if the clause with the largest number of instances will be expanded into more than this number of instances. If run with constraints, the program keeps a running count and will terminate if the estimated total number of clauses would exceed this value . A value of 0 will leave this test disabled.</dd>
</dl>
<p><b>-c</b></p>
<p><b>--constraints</b></p>
<dl> 
 
<dd>Use global purity constraints to restrict the number of instantiations done.</dd>
</dl>
<p><b>-C</b></p>
<p><b>--local-constraints</b></p>
<dl> 
 
<dd>Use local purity constraints to further restrict the number of instantiations done. Implies the previous option. Not yet implemented! Note to self: Split clauses need to get fresh variables if this is to work!</dd>
</dl>
<p><b>-M</b></p>
<p><b>--fix-minisat</b></p>
<dl> 
 
<dd>Fix the preamble to include only the maximum variable index, to compensate for MiniSAT's problematic interpretation of the DIMAC syntax.</dd>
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
