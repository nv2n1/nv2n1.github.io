---
title: "minisat(1)"
name: "minisat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minisat/"
description: "minisat – fast and lightweight SAT solver"
---

<p>minisat – fast and lightweight SAT solver</p> <h2>SYNOPSIS</h2>
<p>minisat [options] input-file result-output-file</p><p>minisat takes as input a plain or gzipped DIMACS formatted file. The satisfiability of this input problem is indicated both via standard output and the return value.</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>minisat</b> command. MiniSat is a minimalistic, open-source SAT solver, developed to help researchers and developers alike to get started on SAT. Winning all the industrial categories of the SAT 2005 competition, MiniSat is a good starting point both for future research in SAT, and for applications using SAT.</p>
<p>Despite the NP completeness of the satisfiability problem of Boolean formulas (SAT), SAT solvers are often able to decide this problem in a reasonable time frame. As all other NP complete problems are reducible to SAT, the solvers have become a general purpose tool for this class of problems.</p> <h2>OPTIONS</h2>
<p><b>--help, --help-verb</b> Show (verbose) summary of options.</p>
<dl> 
<dt><b>-pre, -no-pre</b></dt> 
<dd>Enable (default) or disable preprocessing.</dd> 
<dt><b>-verb {0,1,2}</b></dt> 
<dd>Set the verbosity of informational output (set to 0 for silent, defaults to 1)</dd> 
<dt><b>-cpu-lim &lt;unsigned&gt;</b></dt> 
<dd>Set a limit on CPU time (seconds, defaults to 2147483647).</dd> 
<dt><b>-mem-lim &lt;unsigned&gt;</b></dt> 
<dd>Set a limit on memory usage (MB, defaults to 2147483647).</dd> 
<dt><b>-dimacs &lt;output-file&gt;</b></dt> 
<dd>Print (possibly preprocessed) input problem in DIMACS format and stop.</dd> 
<dt><b>-luby, -no-luby</b></dt> 
<dd>Enable (default) or disable the Luby restart sequence.</dd> 
<dt><b>-rnd-init, -no-rnd-init</b></dt> 
<dd>Randomize the initial activity values (defaults to off).</dd> 
<dt><b>-gc-frac &lt;double&gt;</b></dt> 
<dd>The fraction of wasted memory allowed before a garbage collection is triggered (non-negative, defaults to 0.2).</dd> 
<dt><b>-rinc &lt;double&gt;</b></dt> 
 
<dt><b>-var-decay &lt;double&gt;</b></dt> 
<dd>Variable activity decay factor (0 &lt;= value &lt;= 1, defaults to 0.95).</dd> 
<dt><b>-cla-decay &lt;double&gt;</b></dt> 
<dd>Clause activity decay factor (0 &lt;= value &lt;= 1, defaults to 0.999).</dd> 
<dt><b>-rnd-freq &lt;double&gt;</b></dt> 
<dd>The frequency with which the decision heuristic tries to choose a random variable (0 &lt;= value &lt;= 1, defaults to 0).</dd> 
<dt><b>-rnd-seed &lt;double&gt;</b></dt> 
<dd>Random seed for random variable selection (non-negative, defaults to 9.16483e+07).</dd> 
<dt><b>-phase-saving {0,1,2}</b></dt> 
<dd>Controls the level of phase saving (0=none, 1=limited, 2=full, defaults to 2).</dd> 
<dt><b>-ccmin-mode {0,1,2}</b></dt> 
<dd>Controls conflict clause minimization (0=none, 1=basic, 2=deep, defaults to 2)</dd> 
<dt><b>-rfirst &lt;int&gt;</b></dt> 
<dd>The base restart interval (positive, defaults to 100).</dd> 
<dt><b>-rcheck, -no-rcheck</b></dt> 
<dd>Enable (costly) or disable (default) checking for redundant clauses.</dd> 
<dt><b>-asymm, -no-asymm</b></dt> 
<dd>Shrink clauses by asymmetric branching (disabled by default).</dd> 
<dt><b>-elim, -no-elim</b></dt> 
<dd>Perform variable elimination (enabled by default).</dd> 
<dt><b>-simp-gc-frac &lt;double&gt;</b></dt> 
<dd>The fraction of wasted memory allowed before a garbage collection is triggered during simplification (non-negative, defaults to 0.5).</dd> 
<dt><b>-sub-lim &lt;int&gt;</b></dt> 
<dd>Do not check if subsumption against a clause larger than this value (-1 &lt;= value, defaults to 1000). -1 means no limit.</dd> 
<dt><b>-cl-lim &lt;int&gt;</b></dt> 
<dd>Variables are not eliminated if they produce a resolvent with a length above this limit (-1 &lt;= value, defaults to 20). -1 means no limit.</dd> 
<dt><b>-grow &lt;int&gt;</b></dt> 
<dd>Number of additional clauses that may be introduced when eliminating a variable. Defaults to 0.</dd>
</dl> <h2>EXIT CODES</h2>
<p><b>0</b> if parsing the command line options fails, usage information is requested, or output of the input problem in DIMACS format succeeds. <b>1</b> if interrupted by SIGINT or if an input file cannot be read, <b>3</b> if parsing the input fails, <b>10</b> if found satisfiable, and <b>20</b> if found unsatisfiable.</p> <h2>AUTHOR</h2>
<p>minisat was written by Niklas Een, Niklas Sorensson</p>
<p>This manual page was written by Michael Tautschnig &lt;mt@debian.org&gt;, for the Debian project (but may be used by others).</p>
