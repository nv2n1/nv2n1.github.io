---
title: "eprover(1)"
name: "eprover"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eprover/"
description: "E – manual page for E 3.5.1 Countess Grey (facc36eaf92d70896d830140efc4382df9e8dcdb)"
---

<p>E – manual page for E 3.5.1 Countess Grey (facc36eaf92d70896d830140efc4382df9e8dcdb)</p> <h2>SYNOPSIS</h2>
<pre><code>eprover [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>E 3.5.1 &quot;Countess Grey&quot;</p>
<p>Read a set of first-order (or, in the <b>-ho-version</b>, higher-order) clauses and formulae and try to prove the conjecture (if given) or show the set unsatisfiable.</p> <h2>OPTIONS</h2>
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
 
<dd>Select an output level, greater values imply more verbose output. Level 0 produces nearly no output, level 1 will output each clause as it is processed, level 2 will output generating inferences, level 3 will give a full protocol including rewrite steps and level 4 will include some internal clause renamings. Levels &gt;= 2 also imply PCL2 or TSTP formats (which can be post-processed with suitable tools).</dd>
</dl>
<p><b>-p</b></p>
<p><b>--proof-object[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Generate (and print, in case of success) an internal proof object. Level 0 will not print a proof object, level 1 will build asimple, compact proof object that only contains inference rules and dependencies, level 2 will build a proof object where inferences are unambiguously described by giving inference positions, and level 3 will expand this to a proof object where all intermediate results are explicit. This feature is under development, so far only level 0 and 1 are operational. The proof object will be provided in TPTP-3 or PCL syntax, depending on input format and explicit settings. The <b>--proof-graph</b> option will suppress normal output of the proof object in favour of a graphial representation. The short form or the long form without the optional argument is equivalent to <b>--proof-object</b>=<i>1</i>.</dd>
</dl>
<p><b>--proof-graph[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Generate (and print, in case of success) an internal proof object in the form of a GraphViz dot graph. The optional argument can be 1 (nodes are labelled with just the name of the clause/formula), 2 (nodes are labelled with the TPTP clause/formula) or 3 (nodes also labelled with source/inference record. The option without the optional argument is equivalent to <b>--proof-graph</b>=<i>3</i>.</dd>
</dl>
<p><b>--proof-statistics</b></p>
<dl> 
 
<dd>Print various statistics of the proof object.</dd>
</dl>
<p><b>-d</b></p>
<p><b>--full-deriv</b></p>
<dl> 
 
<dd>Include all derived formuas/clauses in the proof graph/proof object, not just the ones contributing to the actual proof.</dd>
</dl>
<p><b>--force-deriv[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Force output of the derivation even in cases where the prover terminates in an indeterminate state. By default, the deriviation of all processed clauses is included in the derivation object. With argument 2, the derivation of all clauses will be printed. The option without the optional argument is equivalent to <b>--force-deriv</b>=<i>1</i>.</dd>
</dl>
<p><b>--record-gcs</b></p>
<dl> 
 
<dd>Record given-clause selection as separate (pseudo-)inferences and preserve the form of given clauses evaluated and selected via archiving for analysis and possibly machine learning.</dd>
</dl>
<p><b>--training-examples[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Generate and process training examples from the proof search object. Implies <b>--record-gcs</b>. The argument is a binary or of the desired processing. Bit zero prints positive exampels. Bit 1 prints negative examples. Additional selectors will be added later. The option without the optional argument is equivalent to <b>--training-examples</b>=<i>1</i>.</dd>
</dl>
<p><b>--pcl-terms-compressed</b></p>
<dl> 
 
<dd>Print terms in the PCL output in shared representation.</dd>
</dl>
<p><b>--pcl-compact</b></p>
<dl> 
 
<dd>Print PCL steps without additional spaces for formatting (safes disk space for large protocols).</dd>
</dl>
<p><b>--pcl-shell-level[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Determines level to which clauses and formulas are suppressed in the output. Level 0 will print all, level 1 will only print initial clauses/formulas, level 2 will print no clauses or axioms. All levels will still print the dependency graph. The option without the optional argument is equivalent to <b>--pcl-shell-level</b>=<i>1</i>.</dd>
</dl>
<p><b>--print-statistics</b></p>
<dl> 
 
<dd>Print the inference statistics (only relevant for output level &lt;=1, otherwise they are printed automatically.</dd>
</dl>
<p><b>-0</b></p>
<p><b>--print-detailed-statistics</b></p>
<dl> 
 
<dd>Print data about the proof state that is potentially expensive to collect. Includes number of term cells and number of rewrite steps. This implies the previous option.</dd>
</dl>
<p><b>-S</b></p>
<p><b>--print-saturated[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Print the (semi-) saturated clause sets after terminating the saturation process. The argument given describes which parts should be printed in which order. Legal characters are 'teigEIGaA', standing for type declarations, processed positive units, processed negative units, processed non-units, unprocessed positive units, unprocessed negative units, unprocessed non-units, and two types of additional equality axioms, respectively. Equality axioms will only be printed if the original specification contained real equality. In this case, 'a' requests axioms in which a separate substitutivity axiom is given for each argument position of a function or predicate symbol, while 'A' requests a single substitutivity axiom (covering all positions) for each symbol. The short form or the long form without the optional argument is equivalent to <b>--print-saturated</b>=<i>eigEIG</i>.</dd>
</dl>
<p><b>--print-sat-info</b></p>
<dl> 
 
<dd>Print additional information (clause number, weight, etc) as a comment for clauses from the semi-saturated end system.</dd>
</dl>
<p><b>--filter-saturated[=</b>&lt;arg&gt;]</p>
<dl> 
<dt>Filter the</dt> 
<dd>(semi-) saturated clause sets after terminating the</dd>
<dd>saturation process. The argument is a string describing which operations to take (and in which order). Options are 'u' (remove all clauses with more than one literal), 'c' (delete all but one copy of identical clauses, 'n', 'r', 'f' (forward contraction, unit-subsumption only, no rewriting, rewriting with rules only, full rewriting, respectively), and 'N', 'R' and 'F' (as their lower case counterparts, but with non-unit-subsumption enabled as well). The option without the optional argument is equivalent to <b>--filter-saturated</b>=<i>Fc</i>.</dd></dl>
<p><b>--syntax-only</b></p>
<dl> 
 
<dd>Stop after parsing, i.e. only check if the input can be parsed correcly.</dd>
</dl>
<p><b>--print-formulas</b></p>
<dl> 
 
<dd>If the syntax checks out, print back an include-expanded all formula-version of the peoblem, then terminate.</dd>
</dl>
<p><b>--prune</b></p>
<dl> 
 
<dd>Stop after relevancy pruning, SInE pruning, and output of the initial clause- and formula set. This will automatically set output level to 4 so that the pruned problem specification is printed. Note that the desired pruning methods must still be specified (e.g. '--sine=Auto').</dd>
</dl>
<p><b>--cnf</b></p>
<dl> 
 
<dd>Convert the input problem into clause normal form and print it. This is (nearly) equivalent to '--print-saturated=eigEIG <b>--processed-clauses-limit</b>=<i>0</i>' and will by default perform some usually useful simplifications. You can additionally specify e.g. '--no-preprocessing' if you want just the result of CNF translation.</dd>
</dl>
<p><b>--print-pid</b></p>
<dl> 
 
<dd>Print the process id of the prover as a comment after option processing.</dd>
</dl>
<p><b>--print-version</b></p>
<dl> 
 
<dd>Print the version number of the prover as a comment after option processing. Note that unlike <b>-version</b>, the prover will not terminate, but proceed normally.</dd>
</dl>
<p><b>--error-on-empty</b></p>
<dl> 
 
<dd>Return with an error code if the input file contains no clauses. Formally, the empty clause set (as an empty conjunction of clauses) is trivially satisfiable, and E will treat any empty input set as satisfiable. However, in composite systems this is more often a sign that something went wrong. Use this option to catch such bugs.</dd>
</dl>
<p><b>-m</b> &lt;arg&gt;</p>
<p><b>--memory-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Limit the memory the prover may use. The argument is the allowed amount of memory in MB. If you use the argument 'Auto', the system will try to figure out the amount of physical memory of your machine and claim most of it. This option may not work everywhere, due to broken and/or strange behaviour of setrlimit() in some UNIX implementations, and due to the fact that I know of no portable way to figure out the physical memory in a machine. Both the option and the 'Auto' version do work under all tested versions of Solaris and GNU/Linux. Due to problems with limit data types, it is currently impossible to set a limit of more than 2 GB (2048 MB).</dd>
</dl>
<p><b>--cpu-limit[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Limit the (per core) cpu time the prover should run. The optional argument is the CPU time in seconds. The prover will terminate immediately after reaching the time limit, regardless of internal state. As a side effect, this option will inhibit core file writing. Please note that if you use both <b>--cpu-limit</b> and <b>--soft-cpu-limit</b>, the soft limit has to be smaller than the hard limit to have any effect. The option without the optional argument is equivalent to <b>--cpu-limit</b>=<i>300</i>.</dd>
</dl>
<p><b>--soft-cpu-limit[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Limit the cpu time the prover should spend in the main saturation phase. The prover will then terminate gracefully, i.e. it will perform post-processing, filtering and printing of unprocessed clauses, if these options are selected. Note that for some filtering options (in particular those which perform full subsumption), the post-processing time may well be larger than the saturation time. This option is particularly useful if you want to use E as a preprocessor or lemma generator in a larger system. The option without the optional argument is equivalent to <b>--soft-cpu-limit</b>=<i>290</i>.</dd>
</dl>
<p><b>-R</b></p>
<p><b>--resources-info</b></p>
<dl> 
 
<dd>Give some information about the resources used by the prover. You will usually get CPU time information. On systems returning more information with the rusage() system call, you will also get information about memory consumption.</dd>
</dl>
<p><b>--select-strategy=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Select one of the built-in strategies and set all proof search parameters accordingly.</dd>
</dl>
<p><b>--print-strategy[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Print a representation of all search parameters and their setting of a given strategy, then terminate. If no argument is given, the current strategy is printed. Use the reserved name '&gt;all-strats&lt;'to get a description of all built-in strategies, '&gt;all-names&lt;' to get a list of all names of strategies. The option without the optional argument is equivalent to <b>--print-strategy=</b>&gt;current-strategy&lt;.</dd>
</dl>
<p><b>--parse-strategy=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Parse the previously printed representation of strategy and set all proof search parameters accordingly.</dd>
</dl>
<p><b>-C</b> &lt;arg&gt;</p>
<p><b>--processed-clauses-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the maximal number of clauses to process (i.e. the number of traversals of the main-loop).</dd>
</dl>
<p><b>-P</b> &lt;arg&gt;</p>
<p><b>--processed-set-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the maximal size of the set of processed clauses. This differs from the previous option in that redundant and back-simplified processed clauses are not counted.</dd>
</dl>
<p><b>-U</b> &lt;arg&gt;</p>
<p><b>--unprocessed-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the maximal size of the set of unprocessed clauses. This is a termination condition, not something to use to control the deletion of bad clauses. Compare <b>--delete-bad-limit</b>.</dd>
</dl>
<p><b>-T</b> &lt;arg&gt;</p>
<p><b>--total-clause-set-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the maximal size of the set of all clauses. See previous option.</dd>
</dl>
<p><b>--generated-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the maximal number of generated clauses before the proof search stops. This is a reasonable (though not great) estimate of the work done.</dd>
</dl>
<p><b>--tb-insert-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the maximal number of of term bank term top insertions. This is a reasonable (though not great) estimate of the work done.</dd>
</dl>
<p><b>--answers[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set the maximal number of answers to print for existentially quantified questions. Without this option, the prover terminates after the first answer found. If the value is different from 1, the prover is no longer guaranteed to terminate, even if there is a finite number of answers. The option without the optional argument is equivalent to <b>--answers</b>=<i>2147483647</i>.</dd>
</dl>
<p><b>--conjectures-are-questions</b></p>
<dl> 
 
<dd>Treat all conjectures as questions to be answered. This is a wart necessary because CASC-J6 has categories requiring answers, but does not yet support the 'question' type for formulas.</dd>
</dl>
<p><b>-n</b></p>
<p><b>--eqn-no-infix</b></p>
<dl> 
 
<dd>In LOP, print equations in prefix notation equal(x,y).</dd>
</dl>
<p><b>-e</b></p>
<p><b>--full-equational-rep</b></p>
<dl> 
 
<dd>In LOP. print all literals as equations, even non-equational ones.</dd>
</dl>
<p><b>--print-oriented-eqlits-as-rules</b></p>
<dl> 
 
<dd>Print oriented equational literals as rules, using -&gt; in place of =.</dd>
</dl>
<p><b>--lop-in</b></p>
<dl> 
 
<dd>Set E-LOP as the input format. If no input format is selected by this or one of the following options, E will guess the input format based on the first token. It will almost always correctly recognize TPTP-3, but it may misidentify E-LOP files that use TPTP meta-identifiers as logical symbols.</dd>
</dl>
<p><b>--pcl-out</b></p>
<dl> 
 
<dd>Set PCL as the proof object output format.</dd>
</dl>
<p><b>--tptp-in</b></p>
<dl> 
 
<dd>Set TPTP-2 as the input format (but note that includes are still handled according to TPTP-3 semantics).</dd>
</dl>
<p><b>--tptp-out</b></p>
<dl> 
 
<dd>Print TPTP format instead of E-LOP. Implies <b>--eqn-no-infix</b> and will ignore <b>--full-equational-rep</b>.</dd>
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
 
<dd>Set TPTP-3 as the input format TPTP-3 syntax is still under development, and any given version in E may not be fully conforming at all times. E works on all TPTP 8.2.0 FOF and CNF files (including includes).</dd>
</dl>
<p><b>--tstp-out</b></p>
<dl> 
 
<dd>Print output clauses in TPTP-3 syntax. In particular, for output levels &gt;=2, write derivations as TPTP-3 derivations.</dd>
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
<p><b>--auto</b></p>
<dl> 
 
<dd>Automatically determine settings for proof search.</dd>
</dl>
<p><b>--auto-schedule[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Use the (experimental) strategy scheduling. This will try several different fully specified search strategies (aka &quot;Auto-Modes&quot;), one after the other, until a proof or saturation is found, or the time limit is exceeded. The optional argument is the number of CPUs on which the schedule is going to be executed on. By default, the schedule is executed on a single core. To execute on all cores of a system, set the argument to 'Auto', but note that this will use all reported cores (even low-performance efficiency cores, if available on the hardware platform and reported by the OS). The option without the optional argument is equivalent to <b>--auto-schedule</b>=<i>1</i>.</dd>
</dl>
<p><b>--force-preproc-sched=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>When autoscheduling is used, make sure that preprocessing schedule is inserted in the search categories</dd>
</dl>
<p><b>--serialize-schedule=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Convert parallel auto-schedule into serialized one.</dd>
</dl>
<p><b>--satauto-schedule[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Use strategy scheduling without SInE, thus maintaining completeness. The option without the optional argument is equivalent to <b>--satauto-schedule</b>=<i>1</i>.</dd>
</dl>
<p><b>--no-preprocessing</b></p>
<dl> 
 
<dd>Do not perform preprocessing on the initial clause set. Preprocessing currently removes tautologies and orders terms, literals and clauses in a certain (&quot;canonical&quot;) way before anything else happens. Unless limited by one of the following options, it will also unfold equational definitions.</dd>
</dl>
<p><b>--eq-unfold-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>During preprocessing, limit unfolding (and removing) of equational definitions to those where the expanded definition is at most the given limit bigger (in terms of standard weight) than the defined term.</dd>
</dl>
<p><b>--eq-unfold-maxclauses=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>During preprocessing, don't try unfolding of equational definitions if the problem has more than this limit of clauses.</dd>
</dl>
<p><b>--no-eq-unfolding</b></p>
<dl> 
 
<dd>During preprocessing, abstain from unfolding (and removing) equational definitions.</dd>
</dl>
<p><b>--goal-defs[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Introduce Twee-style equational definitions for ground terms in conjecture clauses. The argument can be None, All or Neg, which will only consider ground terms from negative literals in the CNF (to be implemented). The option without the optional argument is equivalent to <b>--goal-defs</b>=<i>All</i>.</dd>
</dl>
<p><b>--goal-subterm-defs</b></p>
<dl> 
 
<dd>Introduce goal definitions for all conjecture ground subterms. The default is to only introduce them for the maximal (with respect to the subterm relation) ground terms in conjecture clauses (to be implemented).</dd>
</dl>
<p><b>--sine[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Apply SInE to prune the unprocessed axioms with the specified filter. 'Auto' will automatically pick a filter. The option without the optional argument is equivalent to <b>--sine</b>=<i>Auto</i>.</dd>
</dl>
<p><b>--rel-pruning-level[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Perform relevancy pruning up to the given level on the unprocessed axioms. The option without the optional argument is equivalent to <b>--rel-pruning-level</b>=<i>3</i>.</dd>
</dl>
<p><b>--presat-simplify[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Before proper saturation do a complete interreduction of the proof state. The option without the optional argument is equivalent to <b>--presat-simplify</b>=<i>true</i>.</dd>
</dl>
<p><b>--ac-handling[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Select AC handling mode, i.e. determine what to do with redundant AC tautologies. The default is equivalent to 'DiscardAll', the other possible values are 'None' (to disable AC handling), 'KeepUnits', and 'KeepOrientable'. The option without the optional argument is equivalent to <b>--ac-handling</b>=<i>KeepUnits</i>.</dd>
</dl>
<p><b>--ac-non-aggressive</b></p>
<dl> 
 
<dd>Do AC resolution on negative literals only on processing (by default, AC resolution is done after clause creation). Only effective if AC handling is not disabled.</dd>
</dl>
<p><b>-W</b> &lt;arg&gt;</p>
<p><b>--literal-selection-strategy=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Choose a strategy for selection of negative literals. There are two special values for this option: NoSelection will select no literal (i.e. perform normal superposition) and NoGeneration will inhibit all generating inferences. For a list of the other (hopefully self-documenting) values run 'eprover <b>-W</b> none'. There are two variants of each strategy. The one prefixed with 'P' will allow paramodulation into maximal positive literals in addition to paramodulation into maximal selected negative literals.</dd>
</dl>
<p><b>--no-generation</b></p>
<dl> 
 
<dd>Don't perform any generating inferences (equivalent to <b>--literal-selection-strategy</b>=<i>NoGeneration</i>).</dd>
</dl>
<p><b>--select-on-processing-only</b></p>
<dl> 
 
<dd>Perform literal selection at processing time only (i.e. select only in the _given clause_), not before clause evaluation. This is relevant because many clause selection heuristics give special consideration to maximal or selected literals.</dd>
</dl>
<p><b>-i</b></p>
<p><b>--inherit-paramod-literals</b></p>
<dl> 
 
<dd>Always select the negative literals a previous inference paramodulated into (if possible). If no such literal exists, select as dictated by the selection strategy.</dd>
</dl>
<p><b>-j</b></p>
<p><b>--inherit-goal-pm-literals</b></p>
<dl> 
 
<dd>In a goal (all negative clause), always select the negative literals a previous inference paramodulated into (if possible). If no such literal exists, select as dictated by the selection strategy.</dd>
</dl>
<p><b>--inherit-conjecture-pm-literals</b></p>
<dl> 
 
<dd>In a conjecture-derived clause, always select the negative literals a previous inference paramodulated into (if possible). If no such literal exists, select as dictated by the selection strategy.</dd>
</dl>
<p><b>--selection-pos-min=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set a lower limit for the number of positive literals a clause must have to be eligible for literal selection.</dd>
</dl>
<p><b>--selection-pos-max=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set a upper limit for the number of positive literals a clause can have to be eligible for literal selection.</dd>
</dl>
<p><b>--selection-neg-min=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set a lower limit for the number of negative literals a clause must have to be eligible for literal selection.</dd>
</dl>
<p><b>--selection-neg-max=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set a upper limit for the number of negative literals a clause can have to be eligible for literal selection.</dd>
</dl>
<p><b>--selection-all-min=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set a lower limit for the number of literals a clause must have to be eligible for literal selection.</dd>
</dl>
<p><b>--selection-all-max=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set an upper limit for the number of literals a clause must have to be eligible for literal selection.</dd>
</dl>
<p><b>--selection-weight-min=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the minimum weight a clause must have to be eligible for literal selection.</dd>
</dl>
<p><b>--prefer-initial-clauses</b></p>
<dl> 
 
<dd>Always process all initial clauses first.</dd>
</dl>
<p><b>-x</b> &lt;arg&gt;</p>
<p><b>--expert-heuristic=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Select one of the clause selection heuristics. Currently at least available: Auto, Weight, StandardWeight, RWeight, FIFO, LIFO, Uniq, UseWatchlist. For a full list check HEURISTICS/che_proofcontrol.c. Auto is recommended if you only want to find a proof. It is special in that it will also set some additional options. To have optimal performance, you also should specify <b>-tAuto</b> to select a good term ordering. LIFO is unfair and will make the prover incomplete. Uniq is used internally and is not very useful in most cases. You can define more heuristics using the option <b>-H</b> (see below).</dd>
</dl>
<p><b>--filter-orphans-limit[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Orphans are unprocessed clauses where one of the parents has been removed by back-simolification. They are redundant and usually removed lazily (i.e. only when they are selected for processing). With this option you can select a limit on back-simplified clauses after which orphans will be eagerly deleted. The option without the optional argument is equivalent to <b>--filter-orphans-limit</b>=<i>100</i>.</dd>
</dl>
<p><b>--forward-contract-limit[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set a limit on the number of processed clauses after which the unprocessed clause set will be re-simplified and reweighted. The option without the optional argument is equivalent to <b>--forward-contract-limit</b>=<i>80000</i>.</dd>
</dl>
<p><b>--delete-bad-limit[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set the number of storage units after which bad clauses are deleted without further consideration. This causes the prover to be potentially incomplete, but will allow you to limit the maximum amount of memory used fairly well. The prover will tell you if a proof attempt failed due to the incompleteness introduced by this option. It is recommended to set this limit significantly higher than <b>--filter-limit</b> or <b>--filter-copies-limit</b>. If you select <b>-xAuto</b> and set a memory limit, the prover will determine a good value automatically. The option without the optional argument is equivalent to <b>--delete-bad-limit</b>=<i>1500000</i>.</dd>
</dl>
<p><b>--assume-completeness</b></p>
<dl> 
 
<dd>There are various way (e.g. the next few options) to configure the prover to be strongly incomplete in the general case. E will detect when such an option is selected and return corresponding exit states (i.e. it will not claim satisfiability just because it ran out of unprocessed clauses). If you _know_ that for your class of problems the selected strategy is still complete, use this option to tell the system that this is the case.</dd>
</dl>
<p><b>--assume-incompleteness</b></p>
<dl> 
 
<dd>This option instructs the prover to assume incompleteness (typically because the axiomatization already is incomplete because axioms have been filtered before they are handed to the system.</dd>
</dl>
<p><b>--disable-eq-factoring</b></p>
<dl> 
 
<dd>Disable equality factoring. This makes the prover incomplete for general non-Horn problems, but helps for some specialized classes. It is not necessary to disable equality factoring for Horn problems, as Horn clauses are not factored anyways.</dd>
</dl>
<p><b>--disable-paramod-into-neg-units</b></p>
<dl> 
 
<dd>Disable paramodulation into negative unit clause. This makes the prover incomplete in the general case, but helps for some specialized classes.</dd>
</dl>
<p><b>--condense</b></p>
<dl> 
 
<dd>Enable condensing for the given clause. Condensing replaces a clause by a more general factor (if such a factor exists).</dd>
</dl>
<p><b>--condense-aggressive</b></p>
<dl> 
 
<dd>Enable condensing for the given and newly generated clauses.</dd>
</dl>
<p><b>--disable-given-clause-fw-contraction</b></p>
<dl> 
 
<dd>Disable simplification and subsumption of the newly selected given clause (clauses are still simplified when they are generated). In general, this breaks some basic assumptions of the DISCOUNT loop proof search procedure. However, there are some problem classes in which this simplifications empirically never occurs. In such cases, we can save significant overhead. The option _should_ work in all cases, but is not expected to improve things in most cases.</dd>
</dl>
<p><b>--simul-paramod</b></p>
<dl> 
 
<dd>Use simultaneous paramodulation to implement superposition. Default is to use plain paramodulation.</dd>
</dl>
<p><b>--oriented-simul-paramod</b></p>
<dl> 
 
<dd>Use simultaneous paramodulation for oriented from-literals. This is an experimental feature.</dd>
</dl>
<p><b>--supersimul-paramod</b></p>
<dl> 
 
<dd>Use supersimultaneous paramodulation to implement superposition. Default is to use plain paramodulation.</dd>
</dl>
<p><b>--oriented-supersimul-paramod</b></p>
<dl> 
 
<dd>Use supersimultaneous paramodulation for oriented from-literals. This is an experimental feature.</dd>
</dl>
<p><b>--split-clauses[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Determine which clauses should be subject to splitting. The argument is the binary 'OR' of values for the desired classes:</dd>
</dl>
<dl> 
<dt>1:</dt> 
<dd>Horn clauses</dd> 
<dt>2:</dt> 
<dd>Non-Horn clauses</dd> 
<dt>4:</dt> 
<dd>Negative clauses</dd> 
<dt>8:</dt> 
<dd>Positive clauses</dd> 
<dt>16:</dt> 
<dd>Clauses with both positive and negative literals</dd>
<dd>Each set bit adds that class to the set of clauses which will be split. The option without the optional argument is equivalent to <b>--split-clauses</b>=<i>7</i>.</dd></dl>
<p><b>--split-method=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Determine how to treat ground literals in splitting. The argument is either '0' to denote no splitting of ground literals (they are all assigned to the first split clause produced), '1' to denote that all ground literals should form a single new clause, or '2', in which case ground literals are treated as usual and are all split off into individual clauses.</dd>
</dl>
<p><b>--split-aggressive</b></p>
<dl> 
 
<dd>Apply splitting to new clauses (after simplification) and before evaluation. By default, splitting (if activated) is only performed on selected clauses.</dd>
</dl>
<p><b>--split-reuse-defs</b></p>
<dl> 
 
<dd>If possible, reuse previous definitions for splitting.</dd>
</dl>
<p><b>--disequality-decomposition[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Enable the disequality decomposition inference. The optional argument is the maximal literal number of clauses considered for the inference. The option without the optional argument is equivalent to <b>--disequality-decomposition</b>=<i>1024</i>.</dd>
</dl>
<p><b>--disequality-decomp-maxarity[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Limit disequality decomposition to function symbols of at most the given arity. The option without the optional argument is equivalent to <b>--disequality-decomp-maxarity</b>=<i>1</i>.</dd>
</dl>
<p><b>-t</b> &lt;arg&gt;</p>
<p><b>--term-ordering=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Select an ordering type (currently Auto, LPO, LPO4, KBO or KBO6). <b>-tAuto</b> is suggested, in particular with <b>-xAuto</b>. KBO and KBO6 are different implementations of the same ordering, KBO6 is usually faster and has had more testing. Similarly, LPO4 is a new, equivalent but superior implementation of LPO.</dd>
</dl>
<p><b>-w</b> &lt;arg&gt;</p>
<p><b>--order-weight-generation=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Select a method for the generation of weights for use with the term ordering. Run 'eprover <b>-w</b> none' for a list of options.</dd>
</dl>
<p><b>--order-weights=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Describe a (partial) assignments of weights to function symbols for term orderings (in particular, KBO). You can specify a list of weights of the form 'f1:w1,f2:w2, ...'. Since a total weight assignment is needed, E will _first_ apply any weight generation scheme specified (or the default one), and then modify the weights as specified. Note that E performs only very basic sanity checks, so you probably can specify weights that break KBO constraints.</dd>
</dl>
<p><b>-G</b> &lt;arg&gt;</p>
<p><b>--order-precedence-generation=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Select a method for the generation of a precedence for use with the term ordering. Run 'eprover <b>-G</b> none' for a list of options.</dd>
</dl>
<p><b>--prec-pure-conj[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set a weight for symbols that occur in conjectures only to determinewhere to place it in the precedence. This value is used for a roughpre-order, the normal schemes only sort within symbols with the sameoccurrence modifier. The option without the optional argument is equivalent to <b>--prec-pure-conj</b>=<i>10</i>.</dd>
</dl>
<p><b>--prec-conj-axiom[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set a weight for symbols that occur in both conjectures and axiomsto determine where to place it in the precedence. This value is used for a rough pre-order, the normal schemes only sort within symbols with the same occurrence modifier. The option without the optional argument is equivalent to <b>--prec-conj-axiom</b>=<i>5</i>.</dd>
</dl>
<p><b>--prec-pure-axiom[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set a weight for symbols that occur in axioms only to determine where to place it in the precedence. This value is used for a rough pre-order, the normal schemes only sort within symbols with the same occurrence modifier. The option without the optional argument is equivalent to <b>--prec-pure-axiom</b>=<i>2</i>.</dd>
</dl>
<p><b>--prec-skolem[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set a weight for Skolem symbols to determine where to place it in the precedence. This value is used for a rough pre-order, the normal schemes only sort within symbols with the same occurrence modifier. The option without the optional argument is equivalent to <b>--prec-skolem</b>=<i>2</i>.</dd>
</dl>
<p><b>--prec-defpred[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set a weight for introduced predicate symbols (usually via definitional CNF or clause splitting) to determine where to place it in the precedence. This value is used for a rough pre-order, the normal schemes only sort within symbols with the same occurrence modifier. The option without the optional argument is equivalent to <b>--prec-defpred</b>=<i>2</i>.</dd>
</dl>
<p><b>-c</b> &lt;arg&gt;</p>
<p><b>--order-constant-weight=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set a special weight &gt; 0 for constants in the term ordering. By default, constants are treated like other function symbols.</dd>
</dl>
<p><b>--precedence[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Describe a (partial) precedence for the term ordering used for the proof attempt. You can specify a comma-separated list of precedence chains, where a precedence chain is a list of function symbols (which all have to appear in the proof problem), connected by &gt;, &lt;, or =. If this option is used in connection with <b>--order-precedence-generation</b>, the partial ordering will be completed using the selected method, otherwise the prover runs with a non-ground-total ordering. The option without the optional argument is equivalent to <b>--precedence=</b>.</dd>
</dl>
<p><b>--lpo-recursion-limit[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set a depth limit for LPO comparisons. Most comparisons do not need more than 10 or 20 levels of recursion. By default, recursion depth is limited to 1000 to avoid stack overflow problems. If the limit is reached, the prover assumes that the terms are uncomparable. Smaller values make the comparison attempts faster, but less exact. Larger values have the opposite effect. Values up to 20000 should be save on most operating systems. If you run into segmentation faults while using LPO or LPO4, first try to set this limit to a reasonable value. If the problem persists, send a bug report ;-) The option without the optional argument is equivalent to <b>--lpo-recursion-limit</b>=<i>100</i>.</dd>
</dl>
<p><b>--restrict-literal-comparisons</b></p>
<dl> 
 
<dd>Make all literals uncomparable in the term ordering (i.e. do not use the term ordering to restrict paramodulation, equality resolution and factoring to certain literals. This is necessary to make Set-of-Support-strategies complete for the non-equational case (It still is incomplete for the equational case, but pretty useless anyways).</dd>
</dl>
<p><b>--literal-comparison=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Modify how literal comparisons are done. 'None' is equivalent to the previous option, 'Normal' uses the normal lifting of the term ordering, 'TFOEqMax' uses the equivalent of a transfinite ordering deciding on the predicate symbol and making equational literals maximal (note that this setting makes the prover incomplere), and 'TFOEqMin' modifies this by making equational symbols minimal.</dd>
</dl>
<p><b>--sos-uses-input-types</b></p>
<dl> 
 
<dd>If input is TPTP format, use TPTP conjectures for initializing the Set of Support. If not in TPTP format, use E-LOP queries (clauses of the form ?-l(X),...,m(Y)). Normally, all negative clauses are used. Please note that most E heuristics do not use this information at all, it is currently only useful for certain parameter settings (including the SimulateSOS priority function).</dd>
</dl>
<p><b>--destructive-er</b></p>
<dl> 
 
<dd>Allow destructive equality resolution inferences on pure-variable literals of the form X!=Y, i.e. replace the original clause with the result of an equality resolution inference on this literal.</dd>
</dl>
<p><b>--strong-destructive-er</b></p>
<dl> 
 
<dd>Allow destructive equality resolution inferences on literals of the form X!=t (where X does not occur in t), i.e. replace the original clause with the result of an equality resolution inference on this literal. Unless I am brain-dead, this maintains completeness, although the proof is rather tricky.</dd>
</dl>
<p><b>--destructive-er-aggressive</b></p>
<dl> 
 
<dd>Apply destructive equality resolution to all newly generated clauses, not just to selected clauses. Implies <b>--destructive-er</b>.</dd>
</dl>
<p><b>--forward-context-sr</b></p>
<dl> 
 
<dd>Apply contextual simplify-reflect with processed clauses to the given clause.</dd>
</dl>
<p><b>--forward-context-sr-aggressive</b></p>
<dl> 
 
<dd>Apply contextual simplify-reflect with processed clauses to new clauses. Implies <b>--forward-context-sr</b>.</dd>
</dl>
<p><b>--backward-context-sr</b></p>
<dl> 
 
<dd>Apply contextual simplify-reflect with the given clause to processed clauses.</dd>
</dl>
<p><b>-g</b></p>
<p><b>--prefer-general-demodulators</b></p>
<dl> 
 
<dd>Prefer general demodulators. By default, E prefers specialized demodulators. This affects in which order the rewrite index is traversed.</dd>
</dl>
<p><b>-F</b> &lt;arg&gt;</p>
<p><b>--forward-demod-level=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the desired level for rewriting of unprocessed clauses. A value of 0 means no rewriting, 1 indicates to use rules (orientable equations) only, 2 indicates full rewriting with rules and instances of unorientable equations. Default behavior is 2.</dd>
</dl>
<p><b>--demod-under-lambda=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Demodulate *closed* subterms under lambdas.</dd>
</dl>
<p><b>--strong-rw-inst</b></p>
<dl> 
 
<dd>Instantiate unbound variables in matching potential demodulators with a small constant terms.</dd>
</dl>
<p><b>-u</b></p>
<p><b>--strong-forward-subsumption</b></p>
<dl> 
 
<dd>Try multiple positions and unit-equations to try to equationally subsume a single new clause. Default is to search for a single position.</dd>
</dl>
<p><b>--satcheck-proc-interval[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Enable periodic SAT checking at the given interval of main loop non-trivial processed clauses. The option without the optional argument is equivalent to <b>--satcheck-proc-interval</b>=<i>5000</i>.</dd>
</dl>
<p><b>--satcheck-gen-interval[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Enable periodic SAT checking whenever the total proof state size increases by the given limit. The option without the optional argument is equivalent to <b>--satcheck-gen-interval</b>=<i>10000</i>.</dd>
</dl>
<p><b>--satcheck-ttinsert-interval[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Enable periodic SAT checking whenever the number of term tops insertions matches the given limit (which grows exponentially). The option without the optional argument is equivalent to <b>--satcheck-ttinsert-interval</b>=<i>5000000</i>.</dd>
</dl>
<p><b>--satcheck[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set the grounding strategy for periodic SAT checking. Note that to enable SAT checking, it is also necessary to set the interval with one of the previous two options. The option without the optional argument is equivalent to <b>--satcheck</b>=<i>FirstConst</i>.</dd>
</dl>
<p><b>--satcheck-decision-limit[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set the number of decisions allowed for each run of the SAT solver. If the option is not given, the built-in value is 10000. Use <b>-1</b> to allow unlimited decision. The option without the optional argument is equivalent to <b>--satcheck-decision-limit</b>=<i>100</i>.</dd>
</dl>
<p><b>--satcheck-normalize-const</b></p>
<dl> 
 
<dd>Use the current normal form (as recorded in the termbank rewrite cache) of the selected constant as the term for the grounding substitution.</dd>
</dl>
<p><b>--satcheck-normalize-unproc</b></p>
<dl> 
 
<dd>Enable re-simplification (heuristic re-revaluation) of unprocessed clauses before grounding for SAT checking.</dd>
</dl>
<p><b>--watchlist[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Give the name for a file containing clauses to be watched for during the saturation process. If a clause is generated that subsumes a watchlist clause, the subsumed clause is removed from the watchlist. The prover will terminate when the watchlist is empty. If you want to use the watchlist for guiding the proof, put the empty clause onto the list and use the built-in clause selection heuristic 'UseWatchlist' (or build a heuristic yourself using the priority functions 'PreferWatchlist' and 'DeferWatchlist'). Use the argument 'Use inline watchlist type' (or no argument) and the special clause type 'watchlist' if you want to put watchlist clauses into the normal input stream. This is only supported for TPTP input formats. The option without the optional argument is equivalent to <b>--watchlist=</b>'Use inline watchlist type'.</dd>
</dl>
<p><b>--static-watchlist[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>This is identical to the previous option, but subsumed clauses willnot be removed from the watchlist (and hence the prover will not terminate if all watchlist clauses have been subsumed. This may be more useful for heuristic guidance. The option without the optional argument is equivalent to <b>--static-watchlist=</b>'Use inline watchlist type'.</dd>
</dl>
<p><b>--no-watchlist-simplification</b></p>
<dl> 
 
<dd>By default, the watchlist is brought into normal form with respect to the current processed clause set and certain simplifications. This option disables simplification for the watchlist.</dd>
</dl>
<p><b>--fw-subsumption-aggressive</b></p>
<dl> 
 
<dd>Perform forward subsumption on newly generated clauses before they are evaluated. This is particularly useful if heuristic evaluation is very expensive, e.g. via externally connected neural networks.</dd>
</dl>
<p><b>--conventional-subsumption</b></p>
<dl> 
 
<dd>Equivalent to <b>--subsumption-indexing</b>=<i>None</i>.</dd>
</dl>
<p><b>--subsumption-indexing=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Determine choice of indexing for (most) subsumption operations. Choices are 'None' for naive subsumption, 'Direct' for direct mapped FV-Indexing, 'Perm' for permuted FV-Indexing and 'PermOpt' for permuted FV-Indexing with deletion of (suspected) non-informative features. Default behaviour is 'Perm'.</dd>
</dl>
<p><b>--fvindex-featuretypes=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Select the feature types used for indexing. Choices are &quot;None&quot; to disable FV-indexing, &quot;AC&quot; for AC compatible features (the default) (literal number and symbol counts), &quot;SS&quot; for set subsumption compatible features (symbol depth), and &quot;All&quot; for all features.Unless you want to measure the effects of the different features, I suggest you stick with the default.</dd>
</dl>
<p><b>--fvindex-maxfeatures[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set the maximum initial number of symbols for feature computation. Depending on the feature selection, a value of X here will convert into 2X+2 features (for set subsumption features), 2X+4 features (for AC-compatible features) or 4X+6 features (if all features are used, the default). Note that the actually used set of features may be smaller than this if the signature does not contain enough symbols.For the Perm and PermOpt version, this is _also_ used to set the maximum depth of the feature vector index. Yes, I should probably make this into two separate options. If you select a small value here, you should probably not use &quot;Direct&quot; for the <b>--subsumption-indexing</b> option. The option without the optional argument is equivalent to <b>--fvindex-maxfeatures</b>=<i>200</i>.</dd>
</dl>
<p><b>--fvindex-slack[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set the number of slots reserved in the index for function symbols that may be introduced into the signature later, e.g. by splitting. If no new symbols are introduced, this just wastes time and memory. If PermOpt is chosen, the slackness slots will be deleted from the index anyways, but will still waste (a little) time in computing feature vectors. The option without the optional argument is equivalent to <b>--fvindex-slack</b>=<i>0</i>.</dd>
</dl>
<p><b>--rw-bw-index[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Select fingerprint function for backwards rewrite index. &quot;NoIndex&quot; will disable paramodulation indexing. For a list of the other values run 'eprover <b>--pm-index</b>=<i>none</i>'. FPX functions will use a fingerprint of X positions, the letters disambiguate between different fingerprints with the same sample size. The option without the optional argument is equivalent to <b>--rw-bw-index</b>=<i>FP7</i>.</dd>
</dl>
<p><b>--pm-from-index[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Select fingerprint function for the index for paramodulation from indexed clauses. &quot;NoIndex&quot; will disable paramodulation indexing. For a list of the other values run 'eprover <b>--pm-index</b>=<i>none</i>'. FPX functionswill use a fingerprint of X positions, the letters disambiguate between different fingerprints with the same sample size. The option without the optional argument is equivalent to <b>--pm-from-index</b>=<i>FP7</i>.</dd>
</dl>
<p><b>--pm-into-index[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Select fingerprint function for the index for paramodulation into the indexed clauses. &quot;NoIndex&quot; will disable paramodulation indexing. For a list of the other values run 'eprover <b>--pm-index</b>=<i>none</i>'. FPX functionswill use a fingerprint of X positions, the letters disambiguate between different fingerprints with the same sample size. The option without the optional argument is equivalent to <b>--pm-into-index</b>=<i>FP7</i>.</dd>
</dl>
<p><b>--fp-index[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Select fingerprint function for all fingerprint indices. See above. The option without the optional argument is equivalent to <b>--fp-index</b>=<i>FP7</i>.</dd>
</dl>
<p><b>--fp-no-size-constr</b></p>
<dl> 
 
<dd>Disable usage of size constraints for matching with fingerprint indexing.</dd>
</dl>
<p><b>--pdt-no-size-constr</b></p>
<dl> 
 
<dd>Disable usage of size constraints for matching with perfect discrimination trees indexing.</dd>
</dl>
<p><b>--pdt-no-age-constr</b></p>
<dl> 
 
<dd>Disable usage of age constraints for matching with perfect discrimination trees indexing.</dd>
</dl>
<p><b>--detsort-rw</b></p>
<dl> 
 
<dd>Sort set of clauses eliminated by backward rewriting using a total syntactic ordering.</dd>
</dl>
<p><b>--detsort-new</b></p>
<dl> 
 
<dd>Sort set of newly generated and backward simplified clauses using a total syntactic ordering.</dd>
</dl>
<p><b>-D</b> &lt;arg&gt;</p>
<p><b>--define-weight-function=</b>&lt;arg&gt;</p>
<dl> 
<dt>Define</dt> 
<dd>a weight function (see manual for details). Later definitions</dd>
<dd>override previous definitions.</dd></dl>
<p><b>-H</b> &lt;arg&gt;</p>
<p><b>--define-heuristic=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Define a clause selection heuristic (see manual for details). Later definitions override previous definitions.</dd>
</dl>
<p><b>--free-numbers</b></p>
<dl> 
 
<dd>Treat numbers (strings of decimal digits) as normal free function symbols in the input. By default, number now are supposed to denote domain constants and to be implicitly different from each other.</dd>
</dl>
<p><b>--free-objects</b></p>
<dl> 
 
<dd>Treat object identifiers (strings in double quotes) as normal free function symbols in the input. By default, object identifiers now represent domain objects and are implicitly different from each other (and from numbers, unless those are declared to be free).</dd>
</dl>
<p><b>--definitional-cnf[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Tune the clausification algorithm to introduces definitions for subformulae to avoid exponential blow-up. The optional argument is a fudge factor that determines when definitions are introduced. 0 disables definitions completely. The default works well. The option without the optional argument is equivalent to <b>--definitional-cnf</b>=<i>24</i>.</dd>
</dl>
<p><b>--fool-unroll=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Enable or disable FOOL unrolling. Useful for some SH problems.</dd>
</dl>
<p><b>--miniscope-limit[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Set the limit of sub-formula-size to miniscope. The build-indefault is 256. Only applies to the new (default) clausification algorithm The option without the optional argument is equivalent to <b>--miniscope-limit</b>=<i>2147483648</i>.</dd>
</dl>
<p><b>--print-types</b></p>
<dl> 
 
<dd>Print the type of every term. Useful for debugging purposes.</dd>
</dl>
<p><b>--app-encode</b></p>
<dl> 
 
<dd>Encodes terms in the proof state using applicative encoding, prints encoded input problem and exits.</dd>
</dl>
<p><b>--arg-cong=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Turns on ArgCong inference rule. Excepts an argument &quot;all&quot; or &quot;max&quot; that applies the rule to all or only literals that are eligible for resolution.</dd>
</dl>
<p><b>--neg-ext=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Turns on NegExt inference rule. Excepts an argument &quot;all&quot; or &quot;max&quot; that applies the rule to all or only literals that are eligible for resolution.</dd>
</dl>
<p><b>--pos-ext=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Turns on PosExt inference rule. Excepts an argument &quot;all&quot; or &quot;max&quot; that applies the rule to all or only literals that are eligible for resolution.</dd>
</dl>
<p><b>--ext-sup-max-depth=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Sets the maximal proof depth of the clause which will be considered for Ext-family of inferences. Negative value disables the rule.</dd>
</dl>
<p><b>--inverse-recognition</b></p>
<dl> 
 
<dd>Enables the recognition of injective function symbols. If such a symbol is recognized, existence of the inverse function is asserted by adding a corresponding axiom.</dd>
</dl>
<p><b>--replace-inj-defs</b></p>
<dl> 
 
<dd>After CNF and before saturation, replaces all clauses that are definitions of injectivity by axiomatization of inverse function.</dd>
</dl>
<p><b>--lift-lambdas=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Should the lambdas be replaced by named fuctions?</dd>
</dl>
<p><b>--eta-normalize=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Which form of eta normalization to perform?</dd>
</dl>
<p><b>--ho-order-kind=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Do we use simple LFHO order or a more advanced Boolean free lambda-KBO?</dd>
</dl>
<p><b>--cnf-lambda-to-forall=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Do we turn equations of the form ^X.s (!)= ^X.t into (?)!X. s (!)= t ?</dd>
</dl>
<p><b>--kbo-lam-weight=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Weight of lambda symbol in KBO.</dd>
</dl>
<p><b>--kbo-db-weight=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Weight of DB var in KBO.</dd>
</dl>
<p><b>--eliminate-leibniz-eq=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Maximal proof depth of the clause on which Leibniz equality elimination should be applied; <b>-1</b> disaables Leibniz equality elimination altogether</dd>
</dl>
<p><b>--unroll-formulas-only=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set to true if you want only formulas to be recognized as definitions during CNF. Default is true.</dd>
</dl>
<p><b>--prim-enum-mode=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Choose the mode of primitive enumeration</dd>
</dl>
<p><b>--prim-enum-max-depth=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Maximal proof depth of a clause on which primitive enumeration is applied. <b>-1</b> disables primitive enumeration</dd>
</dl>
<p><b>--inst-choice-max-depth=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Maximal proof depth of a clause which is going to be scanned for occurrences of defined choice symbol <b>-1</b> disables scanning for choice symbols</dd>
</dl>
<p><b>--local-rw=</b>&lt;arg&gt;</p>
<dl> 
<dt>Enable/disable local rewriting: if the clause is of the form s != t |</dt> 
<dd>C,</dd>
<dd>where s &gt; t, rewrite all occurrences of s with t in C.</dd></dl>
<p><b>--prune-args=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Enable/disable pruning arguments of applied variables.</dd>
</dl>
<p><b>--func-proj-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Maximal number of functional projections</dd>
</dl>
<p><b>--imit-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Maximal number of imitations</dd>
</dl>
<p><b>--ident-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Maximal number of identifications</dd>
</dl>
<p><b>--elim-limit=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Maximal number of eliminations</dd>
</dl>
<p><b>--unif-mode=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Set the mode of unification: either single or multi.</dd>
</dl>
<p><b>--pattern-oracle=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Turn the pattern oracle on or off.</dd>
</dl>
<p><b>--fixpoint-oracle=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Turn the pattern oracle on or off.</dd>
</dl>
<p><b>--max-unifiers=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Maximal number of imitations</dd>
</dl>
<p><b>--max-unif-steps=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Maximal number of variable bindings that can be done in one single call to copmuting the next unifier.</dd>
</dl>
<p><b>--classification-timeout-portion=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Which percentage (from 1 to 99) of the total CPU time will be devoted to problem classification?</dd>
</dl>
<p><b>--preinstantiate-induction=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Abstract unit clauses coming from conjecture and use the abstractions to instantiate clauses that look like the ones coming from induction axioms.</dd>
</dl>
<p><b>--bce=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Turn blocked clause elimination on or off</dd>
</dl>
<p><b>--bce-max-occs=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Stop tracking symbol after it occurs in &lt;arg&gt; clauses Set &lt;arg&gt; to <b>-1</b> disable this limit</dd>
</dl>
<p><b>--pred-elim=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Turn predicate elimination on or off</dd>
</dl>
<p><b>--pred-elim-max-occs=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Stop tracking symbol after it occurs in &lt;arg&gt; clauses Set &lt;arg&gt; to <b>-1</b> disable this limit</dd>
</dl>
<p><b>--pred-elim-tolerance=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Tolerance for predicate elimination measures.</dd>
</dl>
<p><b>--pred-elim-recognize-gates=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Turn gate recognition for predicate elimination on or off</dd>
</dl>
<p><b>--pred-elim-force-mu-decrease=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Require that the square number of distinct free variables decreases when doing predicate elimination. Helps avoid creating huge clauses.</dd>
</dl>
<p><b>--pred-elim-ignore-conj-syms=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Disable eliminating symbols that occur in the conjecture.</dd>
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
