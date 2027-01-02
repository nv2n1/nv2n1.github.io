---
title: "cadical(1)"
name: "cadical"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cadical/"
description: "cadical – CaDiCaL Simplified Satisfiability Solver"
---

<p>cadical – CaDiCaL Simplified Satisfiability Solver</p> <h2>DESCRIPTION</h2>
<p>usage: cadical [ &lt;option&gt; ... ] [ &lt;input&gt; [ &lt;proof&gt; ] ]</p>
<p>where '&lt;option&gt;' is one of the following common options:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>print alternatively only a list of common options</dd> 
<dt><b>--help</b></dt> 
<dd>print this complete list of all options</dd> 
<dt><b>--version</b></dt> 
<dd>print version</dd> 
<dt><b>-n</b></dt> 
<dd>do not print witness (same as '--no-witness')</dd> 
<dt><b>-v</b></dt> 
<dd>increase verbosity (see also '--verbose' below)</dd> 
<dt><b>-q</b></dt> 
<dd>be quiet (same as '--quiet')</dd> 
<dt><b>-t</b> &lt;sec&gt;</dt> 
<dd>set wall clock time limit</dd>
</dl>
<p>Or '&lt;option&gt;' is one of the less common options</p>
<dl> 
<dt><b>-L</b>&lt;rounds&gt;</dt> 
<dd>run local search initially (default '0' rounds)</dd> 
<dt><b>-O</b>&lt;level&gt;</dt> 
<dd>increase limits by '2^&lt;level&gt;' or '10^&lt;level&gt;'</dd> 
<dt><b>-P</b>&lt;rounds&gt;</dt> 
<dd>initial preprocessing (default '0' rounds)</dd>
</dl>
<p>Note there is no separating space for the options above while the following options require a space after the option name:</p>
<dl> 
<dt><b>-c</b> &lt;limit&gt;</dt> 
<dd>limit the number of conflicts (default unlimited)</dd> 
<dt><b>-d</b> &lt;limit&gt;</dt> 
<dd>limit the number of decisions (default unlimited)</dd> 
<dt><b>-o</b> &lt;output&gt;</dt> 
<dd>write simplified CNF in DIMACS format to file</dd> 
<dt><b>-e</b> &lt;extend&gt;</dt> 
<dd>write reconstruction/extension stack to file</dd> 
<dt><b>--force</b> | <b>-f</b></dt> 
<dd>parsing broken DIMACS header and writing proofs</dd> 
<dt><b>--strict</b></dt> 
<dd>strict parsing (no white space in header)</dd> 
<dt><b>-r</b> &lt;sol&gt;</dt> 
<dd>read solution in competition output format to check consistency of learned clauses during testing and debugging</dd> 
<dt><b>-w</b> &lt;sol&gt;</dt> 
<dd>write result including a potential witness solution in competition format to the given file</dd> 
<dt><b>--colors</b></dt> 
<dd>force colored output</dd> 
<dt><b>--no-colors</b></dt> 
<dd>disable colored output to terminal</dd> 
<dt><b>--no-witness</b></dt> 
<dd>do not print witness (see also '-n' above)</dd> 
<dt><b>--build</b></dt> 
<dd>print build configuration</dd> 
<dt><b>--copyright</b></dt> 
<dd>print copyright information</dd>
</dl>
<p>There are pre-defined configurations of advanced internal options:</p>
<dl> 
<dt><b>--default</b></dt> 
<dd>set default advanced internal options</dd> 
<dt><b>--plain</b></dt> 
<dd>disable all internal preprocessing options</dd> 
<dt><b>--sat</b></dt> 
<dd>set internal options to target satisfiable instances</dd> 
<dt><b>--unsat</b></dt> 
<dd>set internal options to target unsatisfiable instances</dd>
</dl>
<p>Or '&lt;option&gt;' is one of the following advanced internal options:</p>
<dl> 
<dt><b>--arena</b>=<i>bool</i></dt> 
<dd>allocate clauses in arena [true]</dd> 
<dt><b>--arenacompact</b>=<i>bool</i></dt> 
<dd>keep clauses compact [true]</dd> 
<dt><b>--arenasort</b>=<i>bool</i></dt> 
<dd>sort clauses in arena [true]</dd> 
<dt><b>--arenatype</b>=<i>1</i>..3</dt> 
<dd>1=clause, 2=var, 3=queue [3]</dd> 
<dt><b>--binary</b>=<i>bool</i></dt> 
<dd>use binary proof format [true]</dd> 
<dt><b>--block</b>=<i>bool</i></dt> 
<dd>blocked clause elimination [false]</dd> 
<dt><b>--blockmaxclslim</b>=<i>1</i>..2e9</dt> 
<dd>maximum clause size [1e5]</dd> 
<dt><b>--blockminclslim</b>=<i>2</i>..2e9</dt> 
<dd>minimum clause size [2]</dd> 
<dt><b>--blockocclim</b>=<i>1</i>..2e9</dt> 
<dd>occurrence limit [1e2]</dd> 
<dt><b>--bump</b>=<i>bool</i></dt> 
<dd>bump variables [true]</dd> 
<dt><b>--bumpreason</b>=<i>bool</i></dt> 
<dd>bump reason literals too [true]</dd> 
<dt><b>--bumpreasondepth</b>=<i>1</i>..3</dt> 
<dd>bump reason depth [1]</dd> 
<dt><b>--check</b>=<i>bool</i></dt> 
<dd>enable internal checking [false]</dd> 
<dt><b>--checkassumptions</b>=<i>bool</i></dt> 
<dd>check assumptions satisfied [true]</dd> 
<dt><b>--checkconstraint</b>=<i>bool</i></dt> 
<dd>check constraint satisfied [true]</dd> 
<dt><b>--checkfailed</b>=<i>bool</i></dt> 
<dd>check failed literals form core [true]</dd> 
<dt><b>--checkfrozen</b>=<i>bool</i></dt> 
<dd>check all frozen semantics [false]</dd> 
<dt><b>--checkproof</b>=<i>0</i>..3</dt> 
<dd>1=drat, 2=lrat, 3=both [3]</dd> 
<dt><b>--checkwitness</b>=<i>bool</i></dt> 
<dd>check witness internally [true]</dd> 
<dt><b>--chrono</b>=<i>0</i>..2</dt> 
<dd>chronological backtracking [1]</dd> 
<dt><b>--chronoalways</b>=<i>bool</i></dt> 
<dd>force always chronological [false]</dd> 
<dt><b>--chronolevelim</b>=<i>0</i>..2e9</dt> 
<dd>chronological level limit [1e2]</dd> 
<dt><b>--chronoreusetrail</b>=<i>bool</i></dt> 
<dd>reuse trail chronologically [true]</dd> 
<dt><b>--compact</b>=<i>bool</i></dt> 
<dd>compact internal variables [true]</dd> 
<dt><b>--compactint</b>=<i>1</i>..2e9</dt> 
<dd>compacting interval [2e3]</dd> 
<dt><b>--compactlim</b>=<i>0</i>..1e3</dt> 
<dd>inactive limit per mille [1e2]</dd> 
<dt><b>--compactmin</b>=<i>1</i>..2e9</dt> 
<dd>minimum inactive limit [1e2]</dd> 
<dt><b>--condition</b>=<i>bool</i></dt> 
<dd>globally blocked clause elim [false]</dd> 
<dt><b>--conditionint</b>=<i>1</i>..2e9</dt> 
<dd>initial conflict interval [1e4]</dd> 
<dt><b>--conditionmaxeff</b>=<i>0</i>..2e9</dt> 
<dd>maximum condition efficiency [1e7]</dd> 
<dt><b>--conditionmaxrat</b>=<i>1</i>..2e9</dt> 
<dd>maximum clause variable ratio [100]</dd> 
<dt><b>--conditionmineff</b>=<i>0</i>..2e9</dt> 
<dd>minimum condition efficiency [1e6]</dd> 
<dt><b>--conditionreleff</b>=<i>1</i>..1e5</dt> 
<dd>relative efficiency per mille [100]</dd> 
<dt><b>--cover</b>=<i>bool</i></dt> 
<dd>covered clause elimination [false]</dd> 
<dt><b>--covermaxclslim</b>=<i>1</i>..2e9</dt> 
<dd>maximum clause size [1e5]</dd> 
<dt><b>--covermaxeff</b>=<i>0</i>..2e9</dt> 
<dd>maximum cover efficiency [1e8]</dd> 
<dt><b>--coverminclslim</b>=<i>2</i>..2e9</dt> 
<dd>minimum clause size [2]</dd> 
<dt><b>--covermineff</b>=<i>0</i>..2e9</dt> 
<dd>minimum cover efficiency [1e6]</dd> 
<dt><b>--coverreleff</b>=<i>1</i>..1e5</dt> 
<dd>relative efficiency per mille [4]</dd> 
<dt><b>--decompose</b>=<i>bool</i></dt> 
<dd>decompose BIG in SCCs and ELS [true]</dd> 
<dt><b>--decomposerounds</b>=<i>1</i>..16</dt> 
<dd>number of decompose rounds [2]</dd> 
<dt><b>--deduplicate</b>=<i>bool</i></dt> 
<dd>remove duplicated binaries [true]</dd> 
<dt><b>--eagersubsume</b>=<i>bool</i></dt> 
<dd>subsume recently learned [true]</dd> 
<dt><b>--eagersubsumelim</b>=<i>1</i>..1e3</dt> 
<dd>limit on subsumed candidates [20]</dd> 
<dt><b>--elim</b>=<i>bool</i></dt> 
<dd>bounded variable elimination [true]</dd> 
<dt><b>--elimands</b>=<i>bool</i></dt> 
<dd>find AND gates [true]</dd> 
<dt><b>--elimaxeff</b>=<i>0</i>..2e9</dt> 
<dd>maximum elimination efficiency [2e9]</dd> 
<dt><b>--elimbackward</b>=<i>bool</i></dt> 
<dd>eager backward subsumption [true]</dd> 
<dt><b>--elimboundmax</b>=<i>-1</i>..2e6</dt> 
<dd>maximum elimination bound [16]</dd> 
<dt><b>--elimboundmin</b>=<i>-1</i>..2e6</dt> 
<dd>minimum elimination bound [0]</dd> 
<dt><b>--elimclslim</b>=<i>2</i>..2e9</dt> 
<dd>resolvent size limit [1e2]</dd> 
<dt><b>--elimequivs</b>=<i>bool</i></dt> 
<dd>find equivalence gates [true]</dd> 
<dt><b>--elimineff</b>=<i>0</i>..2e9</dt> 
<dd>minimum elimination efficiency [1e7]</dd> 
<dt><b>--elimint</b>=<i>1</i>..2e9</dt> 
<dd>elimination interval [2e3]</dd> 
<dt><b>--elimites</b>=<i>bool</i></dt> 
<dd>find if-then-else gates [true]</dd> 
<dt><b>--elimlimited</b>=<i>bool</i></dt> 
<dd>limit resolutions [true]</dd> 
<dt><b>--elimocclim</b>=<i>0</i>..2e9</dt> 
<dd>occurrence limit [1e2]</dd> 
<dt><b>--elimprod</b>=<i>0</i>..1e4</dt> 
<dd>elim score product weight [1]</dd> 
<dt><b>--elimreleff</b>=<i>1</i>..1e5</dt> 
<dd>relative efficiency per mille [1e3]</dd> 
<dt><b>--elimrounds</b>=<i>1</i>..512</dt> 
<dd>usual number of rounds [2]</dd> 
<dt><b>--elimsubst</b>=<i>bool</i></dt> 
<dd>elimination by substitution [true]</dd> 
<dt><b>--elimsum</b>=<i>0</i>..1e4</dt> 
<dd>elimination score sum weight [1]</dd> 
<dt><b>--elimxorlim</b>=<i>2</i>..27</dt> 
<dd>maximum XOR size [5]</dd> 
<dt><b>--elimxors</b>=<i>bool</i></dt> 
<dd>find XOR gates [true]</dd> 
<dt><b>--emagluefast</b>=<i>1</i>..2e9</dt> 
<dd>window fast glue [33]</dd> 
<dt><b>--emaglueslow</b>=<i>1</i>..2e9</dt> 
<dd>window slow glue [1e5]</dd> 
<dt><b>--emajump</b>=<i>1</i>..2e9</dt> 
<dd>window back-jump level [1e5]</dd> 
<dt><b>--emalevel</b>=<i>1</i>..2e9</dt> 
<dd>window back-track level [1e5]</dd> 
<dt><b>--emasize</b>=<i>1</i>..2e9</dt> 
<dd>window learned clause size [1e5]</dd> 
<dt><b>--ematrailfast</b>=<i>1</i>..2e9</dt> 
<dd>window fast trail [1e2]</dd> 
<dt><b>--ematrailslow</b>=<i>1</i>..2e9</dt> 
<dd>window slow trail [1e5]</dd> 
<dt><b>--exteagerreasons</b>=<i>bool</i></dt> 
<dd>eagerly ask for all reasons (0: only when needed) [true]</dd> 
<dt><b>--exteagerrecalc</b>=<i>bool</i></dt> 
<dd>after eagerly asking for reasons recalculate all levels (0: trust the external tool) [true]</dd> 
<dt><b>--externallrat</b>=<i>bool</i></dt> 
<dd>external lrat [false]</dd> 
<dt><b>--flush</b>=<i>bool</i></dt> 
<dd>flush redundant clauses [false]</dd> 
<dt><b>--flushfactor</b>=<i>1</i>..1e3</dt> 
<dd>interval increase [3]</dd> 
<dt><b>--flushint</b>=<i>1</i>..2e9</dt> 
<dd>initial limit [1e5]</dd> 
<dt><b>--forcephase</b>=<i>bool</i></dt> 
<dd>always use initial phase [false]</dd> 
<dt><b>--frat</b>=<i>0</i>..2</dt> 
<dd>1=frat(lrat), 2=frat(drat) [0]</dd> 
<dt><b>--idrup</b>=<i>bool</i></dt> 
<dd>incremental proof format [false]</dd> 
<dt><b>--ilb</b>=<i>bool</i></dt> 
<dd>ILB (incremental lazy backtrack) [false]</dd> 
<dt><b>--ilbassumptions</b>=<i>bool</i></dt> 
<dd>trail reuse for assumptions (ILB-like) [false]</dd> 
<dt><b>--inprocessing</b>=<i>bool</i></dt> 
<dd>enable inprocessing [true]</dd> 
<dt><b>--instantiate</b>=<i>bool</i></dt> 
<dd>variable instantiation [false]</dd>
</dl>
<p><b>--instantiateclslim</b>=<i>2</i>..2e9 minimum clause size [3]</p>
<p><b>--instantiateocclim</b>=<i>1</i>..2e9 maximum occurrence limit [1]</p>
<dl> 
<dt><b>--instantiateonce</b>=<i>bool</i></dt> 
<dd>instantiate each clause once [true]</dd> 
<dt><b>--lidrup</b>=<i>bool</i></dt> 
<dd>linear incremental proof format [false]</dd> 
<dt><b>--lrat</b>=<i>bool</i></dt> 
<dd>use LRAT proof format [false]</dd> 
<dt><b>--lucky</b>=<i>bool</i></dt> 
<dd>search for lucky phases [true]</dd> 
<dt><b>--minimize</b>=<i>bool</i></dt> 
<dd>minimize learned clauses [true]</dd> 
<dt><b>--minimizedepth</b>=<i>0</i>..1e3</dt> 
<dd>minimization depth [1e3]</dd> 
<dt><b>--otfs</b>=<i>bool</i></dt> 
<dd>on-the-fly self subsumption [true]</dd> 
<dt><b>--phase</b>=<i>bool</i></dt> 
<dd>initial phase [true]</dd> 
<dt><b>--probe</b>=<i>bool</i></dt> 
<dd>failed literal probing [true]</dd> 
<dt><b>--probehbr</b>=<i>bool</i></dt> 
<dd>learn hyper binary clauses [true]</dd> 
<dt><b>--probeint</b>=<i>1</i>..2e9</dt> 
<dd>probing interval [5e3]</dd> 
<dt><b>--probemaxeff</b>=<i>0</i>..2e9</dt> 
<dd>maximum probing efficiency [1e8]</dd> 
<dt><b>--probemineff</b>=<i>0</i>..2e9</dt> 
<dd>minimum probing efficiency [1e6]</dd> 
<dt><b>--probereleff</b>=<i>1</i>..1e5</dt> 
<dd>relative efficiency per mille [20]</dd> 
<dt><b>--proberounds</b>=<i>1</i>..16</dt> 
<dd>probing rounds [1]</dd> 
<dt><b>--profile</b>=<i>0</i>..4</dt> 
<dd>profiling level [2]</dd> 
<dt><b>--quiet</b>=<i>bool</i></dt> 
<dd>disable all messages [false]</dd> 
<dt><b>--radixsortlim</b>=<i>0</i>..2e9</dt> 
<dd>radix sort limit [32]</dd> 
<dt><b>--realtime</b>=<i>bool</i></dt> 
<dd>real instead of process time [false]</dd> 
<dt><b>--reduce</b>=<i>bool</i></dt> 
<dd>reduce useless clauses [true]</dd> 
<dt><b>--reduceint</b>=<i>10</i>..1e6</dt> 
<dd>reduce interval [300]</dd> 
<dt><b>--reducetarget</b>=<i>10</i>..1e2</dt> 
<dd>reduce fraction in percent [75]</dd> 
<dt><b>--reducetier1glue</b>=<i>1</i>..2e9</dt> 
<dd>glue of kept learned clauses [2]</dd> 
<dt><b>--reducetier2glue</b>=<i>1</i>..2e9</dt> 
<dd>glue of tier two clauses [6]</dd> 
<dt><b>--reluctant</b>=<i>0</i>..2e9</dt> 
<dd>reluctant doubling period [1024]</dd> 
<dt><b>--reluctantmax</b>=<i>0</i>..2e9</dt> 
<dd>reluctant doubling period [1048576]</dd> 
<dt><b>--rephase</b>=<i>bool</i></dt> 
<dd>enable resetting phase [true]</dd> 
<dt><b>--rephaseint</b>=<i>1</i>..2e9</dt> 
<dd>rephase interval [1e3]</dd> 
<dt><b>--report</b>=<i>bool</i></dt> 
<dd>enable reporting [false]</dd> 
<dt><b>--reportall</b>=<i>bool</i></dt> 
<dd>report even if not successful [false]</dd> 
<dt><b>--reportsolve</b>=<i>bool</i></dt> 
<dd>use solving not process time [false]</dd> 
<dt><b>--restart</b>=<i>bool</i></dt> 
<dd>enable restarts [true]</dd> 
<dt><b>--restartint</b>=<i>1</i>..2e9</dt> 
<dd>restart interval [2]</dd> 
<dt><b>--restartmargin</b>=<i>0</i>..1e2</dt> 
<dd>slow fast margin in percent [10]</dd> 
<dt><b>--restartreusetrail</b>=<i>bool</i></dt> 
<dd>enable trail reuse [true]</dd> 
<dt><b>--restoreall</b>=<i>0</i>..2</dt> 
<dd>restore all clauses (2=really) [0]</dd> 
<dt><b>--restoreflush</b>=<i>bool</i></dt> 
<dd>remove satisfied clauses [false]</dd> 
<dt><b>--reverse</b>=<i>bool</i></dt> 
<dd>reverse variable ordering [false]</dd> 
<dt><b>--score</b>=<i>bool</i></dt> 
<dd>use EVSIDS scores [true]</dd> 
<dt><b>--scorefactor</b>=<i>500</i>..1e3</dt> 
<dd>score factor per mille [950]</dd> 
<dt><b>--seed</b>=<i>0</i>..2e9</dt> 
<dd>random seed [0]</dd> 
<dt><b>--shrink</b>=<i>0</i>..3</dt> 
<dd>shrink conflict clause (1=only with binary, 2=minimize when pulling, 3=full) [3]</dd> 
<dt><b>--shrinkreap</b>=<i>bool</i></dt> 
<dd>use a reap for shrinking [true]</dd> 
<dt><b>--shuffle</b>=<i>bool</i></dt> 
<dd>shuffle variables [false]</dd> 
<dt><b>--shufflequeue</b>=<i>bool</i></dt> 
<dd>shuffle variable queue [true]</dd> 
<dt><b>--shufflerandom</b>=<i>bool</i></dt> 
<dd>not reverse but random [false]</dd> 
<dt><b>--shufflescores</b>=<i>bool</i></dt> 
<dd>shuffle variable scores [true]</dd> 
<dt><b>--stabilize</b>=<i>bool</i></dt> 
<dd>enable stabilizing phases [true]</dd>
</dl>
<p><b>--stabilizefactor</b>=<i>101</i>..2e9 phase increase in percent [200]</p>
<dl> 
<dt><b>--stabilizeint</b>=<i>1</i>..2e9</dt> 
<dd>stabilizing interval [1e3]</dd> 
<dt><b>--stabilizemaxint</b>=<i>1</i>..2e9</dt> 
<dd>maximum stabilizing phase [2e9]</dd> 
<dt><b>--stabilizeonly</b>=<i>bool</i></dt> 
<dd>only stabilizing phases [false]</dd> 
<dt><b>--stats</b>=<i>bool</i></dt> 
<dd>print all statistics at the end of the run [false]</dd> 
<dt><b>--subsume</b>=<i>bool</i></dt> 
<dd>enable clause subsumption [true]</dd> 
<dt><b>--subsumebinlim</b>=<i>0</i>..2e9</dt> 
<dd>watch list length limit [1e4]</dd> 
<dt><b>--subsumeclslim</b>=<i>0</i>..2e9</dt> 
<dd>clause length limit [1e2]</dd> 
<dt><b>--subsumeint</b>=<i>1</i>..2e9</dt> 
<dd>subsume interval [1e4]</dd> 
<dt><b>--subsumelimited</b>=<i>bool</i></dt> 
<dd>limit subsumption checks [true]</dd> 
<dt><b>--subsumemaxeff</b>=<i>0</i>..2e9</dt> 
<dd>maximum subsuming efficiency [1e8]</dd> 
<dt><b>--subsumemineff</b>=<i>0</i>..2e9</dt> 
<dd>minimum subsuming efficiency [1e6]</dd> 
<dt><b>--subsumeocclim</b>=<i>0</i>..2e9</dt> 
<dd>watch list length limit [1e2]</dd> 
<dt><b>--subsumereleff</b>=<i>1</i>..1e5</dt> 
<dd>relative efficiency per mille [1e3]</dd> 
<dt><b>--subsumestr</b>=<i>bool</i></dt> 
<dd>strengthen during subsume [true]</dd> 
<dt><b>--target</b>=<i>0</i>..2</dt> 
<dd>target phases (1=stable only) [1]</dd> 
<dt><b>--terminateint</b>=<i>0</i>..1e4</dt> 
<dd>termination check interval [10]</dd> 
<dt><b>--ternary</b>=<i>bool</i></dt> 
<dd>hyper ternary resolution [true]</dd> 
<dt><b>--ternarymaxadd</b>=<i>0</i>..1e4</dt> 
<dd>max clauses added in percent [1e3]</dd> 
<dt><b>--ternarymaxeff</b>=<i>0</i>..2e9</dt> 
<dd>ternary maximum efficiency [1e8]</dd> 
<dt><b>--ternarymineff</b>=<i>1</i>..2e9</dt> 
<dd>minimum ternary efficiency [1e6]</dd> 
<dt><b>--ternaryocclim</b>=<i>1</i>..2e9</dt> 
<dd>ternary occurrence limit [1e2]</dd> 
<dt><b>--ternaryreleff</b>=<i>1</i>..1e5</dt> 
<dd>relative efficiency per mille [10]</dd> 
<dt><b>--ternaryrounds</b>=<i>1</i>..16</dt> 
<dd>maximum ternary rounds [2]</dd> 
<dt><b>--transred</b>=<i>bool</i></dt> 
<dd>transitive reduction of BIG [true]</dd> 
<dt><b>--transredmaxeff</b>=<i>0</i>..2e9</dt> 
<dd>maximum efficiency [1e8]</dd> 
<dt><b>--transredmineff</b>=<i>0</i>..2e9</dt> 
<dd>minimum efficiency [1e6]</dd> 
<dt><b>--transredreleff</b>=<i>1</i>..1e5</dt> 
<dd>relative efficiency per mille [1e2]</dd> 
<dt><b>--verbose</b>=<i>0</i>..3</dt> 
<dd>more verbose messages [0]</dd> 
<dt><b>--veripb</b>=<i>0</i>..4</dt> 
<dd>odd=checkdeletions, &gt; 2=drat [0]</dd> 
<dt><b>--vivify</b>=<i>bool</i></dt> 
<dd>vivification [true]</dd> 
<dt><b>--vivifyinst</b>=<i>bool</i></dt> 
<dd>instantiate last literal when vivify [true]</dd> 
<dt><b>--vivifymaxeff</b>=<i>0</i>..2e9</dt> 
<dd>maximum efficiency [2e7]</dd> 
<dt><b>--vivifymineff</b>=<i>0</i>..2e9</dt> 
<dd>minimum efficiency [2e4]</dd> 
<dt><b>--vivifyonce</b>=<i>0</i>..2</dt> 
<dd>vivify once: 1=red, 2=red+irr [0]</dd> 
<dt><b>--vivifyredeff</b>=<i>0</i>..1e3</dt> 
<dd>redundant efficiency per mille [75]</dd> 
<dt><b>--vivifyreleff</b>=<i>1</i>..1e5</dt> 
<dd>relative efficiency per mille [20]</dd> 
<dt><b>--walk</b>=<i>bool</i></dt> 
<dd>enable random walks [true]</dd> 
<dt><b>--walkmaxeff</b>=<i>0</i>..2e9</dt> 
<dd>maximum efficiency [1e7]</dd> 
<dt><b>--walkmineff</b>=<i>0</i>..1e7</dt> 
<dd>minimum efficiency [1e5]</dd> 
<dt><b>--walknonstable</b>=<i>bool</i></dt> 
<dd>walk in non-stabilizing phase [true]</dd> 
<dt><b>--walkredundant</b>=<i>bool</i></dt> 
<dd>walk redundant clauses too [false]</dd> 
<dt><b>--walkreleff</b>=<i>1</i>..1e5</dt> 
<dd>relative efficiency per mille [20]</dd>
</dl>
<p>The internal options have their default value printed in brackets after their description. They can also be used in the form '--&lt;name&gt;' which is equivalent to '--&lt;name&gt;=1' and in the form '--no-&lt;name&gt;' which is equivalent to '--&lt;name&gt;=0'. One can also use 'true' instead of '1', 'false' instead of '0', as well as numbers with positive exponent such as '1e3' instead of '1000'.</p>
<p>Alternatively option values can also be specified in the header of the DIMACS file, e.g., 'c <b>--elim</b>=<i>false</i>', or through environment variables, such as 'CADICAL_ELIM=false'. The embedded options in the DIMACS file have highest priority, followed by command line options and then values specified through environment variables.</p>
<p>The input is read from '&lt;input&gt;' assumed to be in DIMACS format. Incremental 'p inccnf' files are supported too with cubes at the end. If '&lt;proof&gt;' is given then a DRAT proof is written to that file.</p>
<p>If '&lt;input&gt;' is missing then the solver reads from '&lt;stdin&gt;', also if '-' is used as input path name '&lt;input&gt;'. Similarly,</p>
<p>For incremental files each cube is solved in turn. The solver stops at the first satisfied cube if there is one and uses that one for the witness to print. Conflict and decision limits are applied to each individual cube solving call while '-P', '-L' and '-t' remain global. Only if all cubes were unsatisfiable the solver prints the standard unsatisfiable solution line ('s UNSATISFIABLE').</p>
<p>By default the proof is stored in the binary DRAT format unless the option '--no-binary' is specified or the proof is written to '&lt;stdout&gt;' and '&lt;stdout&gt;' is connected to a terminal.</p>
<p>The input is assumed to be compressed if it is given explicitly and has a '.gz', '.bz2', '.xz' or '.7z' suffix. The same applies to the output file. In order to use compression and decompression the corresponding utilities 'gzip', 'bzip', 'xz', and '7z' (depending on the format) are required and need to be installed on the system. The solver checks file type signatures though and falls back to non-compressed file reading if the signature does not match.</p>
