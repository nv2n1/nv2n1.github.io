---
title: "cvc4(1)"
name: "cvc4"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvc4/"
description: "cvc4, pcvc4 – an automated theorem prover"
---

<p>cvc4, pcvc4 – an automated theorem prover</p> <h2>SYNOPSIS</h2>
<p>cvc4 [ options ] [ file ]</p><p>pcvc4 [ options ] [ file ]</p><h2>DESCRIPTION</h2>
<p><b>cvc4</b> is an automated theorem prover for first-order formulas with respect to background theories of interest. <b>pcvc4</b> is CVC4's &quot;portfolio&quot; variant, which is capable of running multiple CVC4 instances in parallel, configured differently.</p>
<p>With <i>file</i> , commands are read from <i>file</i> and executed. CVC4 supports the SMT-LIB (versions 1.2 and 2.0) input format, as well as its own native “presentation language” (see <b>cvc4</b>(5) ), which is similar in many respects to CVC3's presentation language, but not identical.</p>
<p>If <i>file</i> is unspecified, standard input is read (and the <b>CVC4</b> presentation language is assumed). If <i>file</i> is unspecified and <b>CVC4</b> is connected to a terminal, interactive mode is assumed.</p>
 <h2>COMMON OPTIONS</h2>
<dl> 
<dt>Each option marked with [*] has a --no-OPTIONNAME variant, which reverses the sense of the option.</dt> 
<dd> <p>$</p> <p>$</p>  </dd> 
<dt>Each option marked with [*] has a --no-OPTIONNAME variant, which reverses the sense of the option.</dt> 

</dl> <h2>DIAGNOSTICS</h2>
<p><b>CVC4</b> reports all syntactic and semantic errors on standard error.</p> <h2>HISTORY</h2>
<p>The <b>CVC4</b> effort is the culmination of fifteen years of theorem proving research, starting with the <i>Stanford Validity Checker (SVC)</i> in 1996.</p>
<p>SVC's successor, the <i>Cooperating Validity Checker (CVC),</i> had a more optimized internal design, produced proofs, used the <i>Chaff</i> SAT solver, and featured a number of usability enhancements. Its name comes from the cooperative nature of decision procedures in Nelson-Oppen theory combination, which share amongst each other equalities between shared terms.</p>
<p>CVC Lite, first made available in 2003, was a rewrite of CVC that attempted to make CVC more flexible (hence the “lite”) while extending the feature set: CVCLite supported quantifiers where its predecessors did not. CVC3 was a major overhaul of portions of CVC Lite: it added better decision procedure implementations, added support for using MiniSat in the core, and had generally better performance.</p>
<p>CVC4 is the new version, the fifth generation of this validity checker line that is now celebrating fifteen years of heritage. It represents a complete re-evaluation of the core architecture to be both performant and to serve as a cutting-edge research vehicle for the next several years. Rather than taking CVC3 and redesigning problem parts, we've taken a clean-room approach, starting from scratch. Before using any designs from CVC3, we have thoroughly scrutinized, vetted, and updated them. Many parts of CVC4 bear only a superficial resemblance, if any, to their correspondent in CVC3.</p>
<p>However, CVC4 is fundamentally similar to CVC3 and many other modern SMT solvers: it is a DPLL( <i>T</i> ) solver, with a SAT solver at its core and a delegation path to different decision procedure implementations, each in charge of solving formulas in some background theory.</p>
<p>The re-evaluation and ground-up rewrite was necessitated, we felt, by the performance characteristics of CVC3. CVC3 has many useful features, but some core aspects of the design led to high memory use, and the use of heavyweight computation (where more nimble engineering approaches could suffice) makes CVC3 a much slower prover than other tools. As these designs are central to CVC3, a new version was preferable to a selective re-engineering, which would have ballooned in short order.</p> <h2>VERSION</h2>
<p>This manual page refers to <b>CVC4</b> version CVC4_RELEASE_STRING.</p> <h2>BUGS</h2>
<p>An issue tracker for the CVC4 project is maintained at <b>https://github.com/CVC4/CVC4/issues</b>.</p> <h2>AUTHORS</h2>
<p><b>CVC4</b> is developed by a team of researchers at Stanford University and the University of Iowa. See the AUTHORS file in the distribution for a full list of contributors.</p> <h2>SEE ALSO</h2>
<p><b>libcvc4</b>(3), <b>libcvc4parser</b>(3)</p>
<p>Additionally, the CVC4 wiki contains useful information about the design and internals of CVC4. It is maintained at <b>http://cvc4.cs.stanford.edu/wiki/</b>.</p>
