---
title: "cryptominisat5(1)"
name: "cryptominisat5"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cryptominisat5/"
description: "cryptominisat5 – manual page for cryptominisat5 5.11.21"
---

<p>cryptominisat5 – manual page for cryptominisat5 5.11.21</p> <h2>SYNOPSIS</h2>
<pre><code>cryptominisat5 [--help] [--version] [--help VAR] [--version] [--verb VAR] [--maxtime VAR] [--maxconfl VAR] [--random VAR] [--threads VAR] [--mult VAR] [--nextm VAR] [--memoutmult VAR] [--maxsol VAR] [--polar VAR] [--scc VAR] [--restart VAR] [--rstfirst VAR] [--gluehist VAR] [--lwrbndblkrest VAR] [--locgmult VAR] [--ratiogluegeom VAR] [--blockingglue VAR] [--gluecut0 VAR] [--gluecut1 VAR] [--adjustglue VAR] [--everylev1 VAR] [--everylev2 VAR] [--lev1usewithin VAR] [--branchstr VAR] [--nobansol] [--debuglib VAR] [--breakid VAR] [--breakideveryn VAR] [--breakidmaxlits VAR] [--breakidmaxcls VAR] [--breakidmaxvars VAR] [--breakidtime VAR] [--breakidcls VAR] [--breakidmatrix VAR] [--sls VAR] [--slstype VAR] [--slsmaxmem VAR] [--slseveryn VAR] [--yalsatmems VAR] [--walksatruns VAR] [--slsgetphase VAR] [--slsccnraspire VAR] [--slstobump VAR] [--slstobumpmaxpervar VAR] [--slsbumptype VAR] [--transred VAR] [--intree VAR] [--intreemaxm VAR] [--otfhyper VAR] [--schedsimp VAR] [--presimp VAR] [--allpresimp VAR] [--nonstop VAR] [--maxnumsimppersolve VAR] [--schedule VAR] [--preschedule VAR] [--occsimp VAR] [--confbtwsimp VAR] [--confbtwsimpinc VAR] [--tern VAR] [--terntimelim VAR] [--ternkeep VAR] [--terncreate VAR] [--ternbincreate VAR] [--occredmax VAR] [--occredmaxmb VAR] [--occirredmaxmb VAR] [--strengthen VAR] [--weakentimelim VAR] [--substimelim VAR] [--substimelimbinratio VAR] [--substimelimlongratio VAR] [--strstimelim VAR] [--sublonggothrough VAR] [--bva VAR] [--bvaeveryn VAR] [--bvalim VAR] [--bva2lit VAR] [--bvato VAR] [--varelim VAR] [--varelimto VAR] [--varelimover VAR] [--emptyelim VAR] [--varelimmaxmb VAR] [--eratio VAR] [--varelimcheckres VAR] [--xor VAR] [--maxxorsize VAR] [--xorfindtout VAR] [--varsperxorcut VAR] [--maxxormat VAR] [--forcepreservexors VAR] [--gates VAR] [--printgatedot VAR] [--gatefindto VAR] [--recur VAR] [--moreminim VAR] [--moremoreminim VAR] [--moremorealways VAR] [--decbased VAR] [--updateglueonanalysis VAR] [--maxgluehistltlimited VAR] [--diffdeclevelchrono VAR] [--verbstat VAR] [--verbrestart VAR] [--verballrestarts VAR] [--printsol,s VAR] [--restartprint VAR] [--distill VAR] [--distillbin VAR] [--distillmaxm VAR] [--distillincconf VAR] [--distillminconf VAR] [--distilltier0ratio VAR] [--distilltier1ratio VAR] [--distillirredalsoremratio VAR] [--distillirrednoremratio VAR] [--distillshuffleeveryn VAR] [--distillsort VAR] [--renumber VAR] [--mustconsolidate VAR] [--savemem VAR] [--mustrenumber VAR] [--fullwatchconseveryn VAR] [--strmaxt VAR] [--implicitmanip VAR] [--implsubsto VAR] [--implstrto VAR] [--cardfind VAR] [--sync VAR] [--clearinter VAR] [--zero-exit-status] [--printtimes VAR] [--maxsccdepth VAR] [--simfrat VAR] [--sampling VAR] [--onlysampling] [--assump VAR] [--maxmatrixrows VAR] [--maxmatrixcols VAR] [--autodisablegauss VAR] [--minmatrixrows VAR] [--maxnummatrices VAR] [--detachxor VAR] [--useallmatrixes VAR] [--detachverb VAR] [--gaussusefulcutoff VAR] [--dumpresult VAR] files</code></pre><h2>DESCRIPTION</h2>
<p>A universal, fast SAT solver with XOR and Gaussian Elimination support. Input can be either plain or gzipped DIMACS with XOR extension</p>
<p>cryptominisat5 [options] inputfile [frat-file]</p> <h3>Positional arguments:</h3>
<dl> 
<dt>files</dt> 
<dd>input file and FRAT output [nargs: 0 or more]</dd>
</dl> <h3>Optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>shows help message and exits</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>prints version information and exits</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print extensive help [nargs=0..1] [default: false]</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version info</dd> 
<dt><b>--verb</b></dt> 
<dd>[0-10] Verbosity of solver. 0 = only solution [nargs=0..1] [default: 1]</dd> 
<dt><b>--maxtime</b></dt> 
<dd>Stop solving after this much time (s)</dd> 
<dt><b>--maxconfl</b></dt> 
<dd>Stop solving after this many conflicts</dd> 
<dt><b>-r</b>, <b>--random</b></dt> 
<dd>[0..] Random seed [nargs=0..1] [default: 0]</dd> 
<dt><b>-t</b>, <b>--threads</b></dt> 
<dd>Number of threads [nargs=0..1] [default: 1]</dd> 
<dt><b>-m</b>, <b>--mult</b></dt> 
<dd>Time multiplier for all simplification cutoffs [nargs=0..1] [default: 3]</dd> 
<dt><b>--nextm</b></dt> 
<dd>Global multiplier when the next inprocessing should take place [nargs=0..1] [default: 1]</dd> 
<dt><b>--memoutmult</b></dt> 
<dd>Multiplier for memory-out checks on inprocessing functions. It limits things such as clause-link-in. Useful when you have limited memory but still want to do some inprocessing [nargs=0..1] [default: 1]</dd> 
<dt><b>--maxsol</b></dt> 
<dd>Search for given amount of solutions. Thanks to Jannis Harder for the decision-based banning idea [nargs=0..1] [default: 1]</dd> 
<dt><b>--polar</b></dt> 
<dd>{true,false,rnd,auto,stable} Selects polarity mode. 'true' -&gt; selects only positive polarity when branching. 'false' -&gt; selects only negative polarity when branching. 'auto' -&gt; selects last polarity used (also called 'caching') [nargs=0..1] [default: &quot;auto&quot;]</dd> 
<dt><b>--scc</b></dt> 
<dd>Find equivalent literals through SCC and replace them [nargs=0..1] [default: 1]</dd> 
<dt><b>--restart</b></dt> 
<dd>{geom, glue, luby} Restart strategy to follow. [nargs=0..1] [default: &quot;auto&quot;]</dd> 
<dt><b>--rstfirst</b></dt> 
<dd>The size of the base restart [nargs=0..1] [default: 100]</dd> 
<dt><b>--gluehist</b></dt> 
<dd>The size of the moving window for short-term glue history of redundant clauses. If higher, the minimal number of conflicts between restarts is longer [nargs=0..1] [default: 50]</dd> 
<dt><b>--lwrbndblkrest</b></dt> 
<dd>Lower bound on blocking restart <b>--</b> don't block before this many conflicts [nargs=0..1] [default: 10000]</dd> 
<dt><b>--locgmult</b></dt> 
<dd>The multiplier used to determine if we should restart during glue-based restart [nargs=0..1] [default: 0.8]</dd> 
<dt><b>--ratiogluegeom</b></dt> 
<dd>Ratio of glue vs geometric restarts <b>--</b> more is more glue [nargs=0..1] [default: 5]</dd> 
<dt><b>--blockingglue</b></dt> 
<dd>Do blocking restart for glues [nargs=0..1] [default: 1]</dd> 
<dt><b>--gluecut0</b></dt> 
<dd>Glue value for lev 0 ('keep') cut [nargs=0..1] [default: 3]</dd> 
<dt><b>--gluecut1</b></dt> 
<dd>Glue value for lev 1 cut ('give another shot' [nargs=0..1] [default: 6]</dd> 
<dt><b>--adjustglue</b></dt> 
<dd>If more than this % of clauses is LOW glue (level 0) then lower the glue cutoff by 1 <b>--</b> once and never again [nargs=0..1] [default: 0.7]</dd> 
<dt><b>--everylev1</b></dt> 
<dd>Reduce lev1 clauses every N [nargs=0..1] [default: 10000]</dd> 
<dt><b>--everylev2</b></dt> 
<dd>Reduce lev2 clauses every N [nargs=0..1] [default: 15000]</dd> 
<dt><b>--lev1usewithin</b></dt> 
<dd>Learnt clause must be used in lev1 within this timeframe or be dropped to lev2 [nargs=0..1] [default: 70000]</dd> 
<dt><b>--branchstr</b></dt> 
<dd>Branch strategy string that switches between different branch strategies while solving e.g. 'vsids1+vsids2' [nargs=0..1] [default: &quot;vmtf+vsids&quot;]</dd> 
<dt><b>--nobansol</b></dt> 
<dd>Don't ban the solution once it's found</dd> 
<dt><b>--debuglib</b></dt> 
<dd>Parse special comments to run solve/simplify during parsing of CNF</dd> 
<dt><b>--breakid</b></dt> 
<dd>Run BreakID to break symmetries. [nargs=0..1] [default: true]</dd> 
<dt><b>--breakideveryn</b></dt> 
<dd>Run BreakID every N simplification iterations [nargs=0..1] [default: 5]</dd> 
<dt><b>--breakidmaxlits</b></dt> 
<dd>Maximum number of literals in thousands. If exceeded, BreakID will not run [nargs=0..1] [default: 3500]</dd> 
<dt><b>--breakidmaxcls</b></dt> 
<dd>Maximum number of clauses in thousands. If exceeded, BreakID will not run [nargs=0..1] [default: 600]</dd> 
<dt><b>--breakidmaxvars</b></dt> 
<dd>Maximum number of variables in thousands. If exceeded, BreakID will not run [nargs=0..1] [default: 300]</dd> 
<dt><b>--breakidtime</b></dt> 
<dd>Maximum number of steps taken during automorphism finding. [nargs=0..1] [default: 2000]</dd> 
<dt><b>--breakidcls</b></dt> 
<dd>Maximum number of breaking clauses per permutation. [nargs=0..1] [default: 50]</dd> 
<dt><b>--breakidmatrix</b></dt> 
<dd>Detect matrix row interchangability [nargs=0..1] [default: true]</dd> 
<dt><b>--sls</b></dt> 
<dd>Run SLS during simplification [nargs=0..1] [default: 1]</dd> 
<dt><b>--slstype</b></dt> 
<dd>Which SLS to run. Allowed values: walksat, yalsat, ccnr, ccnr_yalsat [nargs=0..1] [default: &quot;ccnr&quot;]</dd> 
<dt><b>--slsmaxmem</b></dt> 
<dd>Maximum number of MB to give to SLS solver. Doesn't run SLS solver if the memory usage would be more than this. [nargs=0..1] [default: 500]</dd> 
<dt><b>--slseveryn</b></dt> 
<dd>Run SLS solver every N simplifications only [nargs=0..1] [default: 2]</dd> 
<dt><b>--yalsatmems</b></dt> 
<dd>Run Yalsat with this many mems*million timeout. Limits time of yalsat run [nargs=0..1] [default: 10]</dd> 
<dt><b>--walksatruns</b></dt> 
<dd>Max 'runs' for WalkSAT. Limits time of WalkSAT run [nargs=0..1] [default: 50]</dd> 
<dt><b>--slsgetphase</b></dt> 
<dd>Get phase from SLS solver, set as new phase for CDCL [nargs=0..1] [default: 1]</dd> 
<dt><b>--slsccnraspire</b></dt> 
<dd>Turn aspiration on/off for CCANR [nargs=0..1] [default: 1]</dd> 
<dt><b>--slstobump</b></dt> 
<dd>How many variables to bump in CCNR [nargs=0..1] [default: 100]</dd> 
<dt><b>--slstobumpmaxpervar</b></dt> 
<dd>How many times to bump an individual variable's activity in CCNR [nargs=0..1] [default: 100]</dd> 
<dt><b>--slsbumptype</b></dt> 
<dd>How to calculate what variable to bump. 1 = clause-based, 2 = var-flip-based, 3 = var-score-based [nargs=0..1] [default: 6]</dd> 
<dt><b>--transred</b></dt> 
<dd>Remove useless binary clauses (transitive reduction) [nargs=0..1] [default: 1]</dd> 
<dt><b>--intree</b></dt> 
<dd>Carry out intree-based probing [nargs=0..1] [default: 1]</dd> 
<dt><b>--intreemaxm</b></dt> 
<dd>Time in mega-bogoprops to perform intree probing [nargs=0..1] [default: 400]</dd> 
<dt><b>--otfhyper</b></dt> 
<dd>Perform hyper-binary resolution during probing [nargs=0..1] [default: 1]</dd> 
<dt><b>--schedsimp</b></dt> 
<dd>Perform simplification rounds. If 0, we never perform any. [nargs=0..1] [default: 1]</dd> 
<dt><b>--presimp</b></dt> 
<dd>Perform simplification at the very start [nargs=0..1] [default: 0]</dd> 
<dt><b>--allpresimp</b></dt> 
<dd>Perform simplification at EVERY start <b>--</b> only matters in library mode [nargs=0..1] [default: 0]</dd> 
<dt><b>-n</b>, <b>--nonstop</b></dt> 
<dd>Never stop the search() process in class SATSolver [nargs=0..1] [default: 0]</dd> 
<dt><b>--maxnumsimppersolve</b></dt> 
<dd>Maximum number of simplifiactions to perform for every solve() call. After this, no more inprocessing will take place. [nargs=0..1] [default: 25]</dd> 
<dt><b>--schedule</b></dt> 
<dd>Schedule for simplification during run</dd> 
<dt><b>--preschedule</b></dt> 
<dd>Schedule for simplification at startup</dd> 
<dt><b>--occsimp</b></dt> 
<dd>Perform occurrence-list-based optimisations (variable elimination, subsumption, bounded variable addition...) [nargs=0..1] [default: 1]</dd> 
<dt><b>--confbtwsimp</b></dt> 
<dd>Start first simplification after this many conflicts [nargs=0..1] [default: 40000]</dd> 
<dt><b>--confbtwsimpinc</b></dt> 
<dd>Simp rounds increment by this power of N [nargs=0..1] [default: 1.4]</dd> 
<dt><b>--tern</b></dt> 
<dd>Perform Ternary resolution [nargs=0..1] [default: true]</dd> 
<dt><b>--terntimelim</b></dt> 
<dd>Time-out in bogoprops M of ternary resolution as per paper 'Look-Ahead Versus Look-Back for Satisfiability Problems' [nargs=0..1] [default: 100]</dd> 
<dt><b>--ternkeep</b></dt> 
<dd>Keep ternary resolution clauses only if they are touched within this multiple of 'lev1usewithin' [nargs=0..1] [default: 5]</dd> 
<dt><b>--terncreate</b></dt> 
<dd>Create only this multiple (of linked in cls) ternary resolution clauses per simp run [nargs=0..1] [default: 0.3]</dd> 
<dt><b>--ternbincreate</b></dt> 
<dd>Allow ternary resolving to generate binary clauses [nargs=0..1] [default: 0]</dd> 
<dt><b>--occredmax</b></dt> 
<dd>Don't add to occur list any redundant clause larger than this [nargs=0..1] [default: 50]</dd> 
<dt><b>--occredmaxmb</b></dt> 
<dd>Don't allow redundant occur size to be beyond this many MB [nargs=0..1] [default: 600]</dd> 
<dt><b>--occirredmaxmb</b></dt> 
<dd>Don't allow irredundant occur size to be beyond this many MB [nargs=0..1] [default: 2500]</dd> 
<dt><b>--strengthen</b></dt> 
<dd>Perform clause contraction through self-subsuming resolution as part of the occurrence-subsumption system [nargs=0..1] [default: 1]</dd> 
<dt><b>--weakentimelim</b></dt> 
<dd>Time-out in bogoprops M of weakeaning used [nargs=0..1] [default: 300]</dd> 
<dt><b>--substimelim</b></dt> 
<dd>Time-out in bogoprops M of subsumption of long clauses with long clauses, after computing occur [nargs=0..1] [default: 300]</dd> 
<dt><b>--substimelimbinratio</b></dt> 
<dd>Ratio of subsumption time limit to spend on sub&amp;str long clauses with bin [nargs=0..1] [default: 0.1]</dd> 
<dt><b>--substimelimlongratio</b></dt> 
<dd>Ratio of subsumption time limit to spend on sub long clauses with long [nargs=0..1] [default: 0.9]</dd> 
<dt><b>--strstimelim</b></dt> 
<dd>Time-out in bogoprops M of strengthening of long clauses with long clauses, after computing occur [nargs=0..1] [default: 300]</dd> 
<dt><b>--sublonggothrough</b></dt> 
<dd>How many times go through subsume [nargs=0..1] [default: 1]</dd> 
<dt><b>--bva</b></dt> 
<dd>Perform bounded variable addition [nargs=0..1] [default: 1]</dd> 
<dt><b>--bvaeveryn</b></dt> 
<dd>Perform BVA only every N occ-simplify calls [nargs=0..1] [default: 7]</dd> 
<dt><b>--bvalim</b></dt> 
<dd>Maximum number of variables to add by BVA per call [nargs=0..1] [default: 250000]</dd> 
<dt><b>--bva2lit</b></dt> 
<dd>BVA with 2-lit difference hack, too. Beware, this reduces the effectiveness of 1-lit diff [nargs=0..1] [default: 1]</dd> 
<dt><b>--bvato</b></dt> 
<dd>BVA time limit in bogoprops M [nargs=0..1] [default: 50]</dd> 
<dt><b>--varelim</b></dt> 
<dd>Perform variable elimination as per Een and Biere [nargs=0..1] [default: 1]</dd> 
<dt><b>--varelimto</b></dt> 
<dd>Var elimination bogoprops M time limit [nargs=0..1] [default: 750]</dd> 
<dt><b>--varelimover</b></dt> 
<dd>Do BVE until the resulting no. of clause increase is less than X. Only power of 2 makes sense, i.e. 2,4,8... [nargs=0..1] [default: 16]</dd> 
<dt><b>--emptyelim</b></dt> 
<dd>Perform empty resolvent elimination using bit-map trick [nargs=0..1] [default: 1]</dd> 
<dt><b>--varelimmaxmb</b></dt> 
<dd>Maximum extra MB of memory to use for new clauses during varelim [nargs=0..1] [default: 1000]</dd> 
<dt><b>--eratio</b></dt> 
<dd>Eliminate this ratio of free variables at most per variable elimination iteration [nargs=0..1] [default: 1.6]</dd> 
<dt><b>--varelimcheckres</b></dt> 
<dd>BVE should check whether resolvents subsume others and check for exact size increase [nargs=0..1] [default: 0]</dd> 
<dt><b>--xor</b></dt> 
<dd>Discover long XORs [nargs=0..1] [default: 1]</dd> 
<dt><b>--maxxorsize</b></dt> 
<dd>Maximum XOR size to find [nargs=0..1] [default: 7]</dd> 
<dt><b>--xorfindtout</b></dt> 
<dd>Time limit for finding XORs [nargs=0..1] [default: 400]</dd> 
<dt><b>--varsperxorcut</b></dt> 
<dd>Number of _real_ variables per XOR when cutting them. So 2 will have XORs of size 4 because 1 = connecting to previous, 1 = connecting to next, 2 in the midde. If the XOR is 4 long, it will be just one 4-long XOR, no connectors [nargs=0..1] [default: 2]</dd> 
<dt><b>--maxxormat</b></dt> 
<dd>Maximum matrix size (=num elements) that we should try to echelonize [nargs=0..1] [default: 400]</dd> 
<dt><b>--forcepreservexors</b></dt> 
<dd>Force preserving XORs when they have been found. Easier to make sure XORs are not lost through simplifiactions such as strenghtening [nargs=0..1] [default: 1]</dd> 
<dt><b>--gates</b></dt> 
<dd>Find gates. [nargs=0..1] [default: 0]</dd> 
<dt><b>--printgatedot</b></dt> 
<dd>Print gate structure regularly to file 'gatesX.dot' [nargs=0..1] [default: 0]</dd> 
<dt><b>--gatefindto</b></dt> 
<dd>Max time in bogoprops M to find gates [nargs=0..1] [default: 200]</dd> 
<dt><b>--recur</b></dt> 
<dd>Perform recursive minimisation [nargs=0..1] [default: 1]</dd> 
<dt><b>--moreminim</b></dt> 
<dd>Perform strong minimisation at conflict gen. [nargs=0..1] [default: 1]</dd> 
<dt><b>--moremoreminim</b></dt> 
<dd>Perform even stronger minimisation at conflict gen. [nargs=0..1] [default: 2]</dd> 
<dt><b>--moremorealways</b></dt> 
<dd>Always strong-minimise clause [nargs=0..1] [default: 0]</dd> 
<dt><b>--decbased</b></dt> 
<dd>Create decision-based conflict clauses when the UIP clause is too large [nargs=0..1] [default: 1]</dd> 
<dt><b>--updateglueonanalysis</b></dt> 
<dd>Update glues while analyzing [nargs=0..1] [default: 1]</dd> 
<dt><b>--maxgluehistltlimited</b></dt> 
<dd>Maximum glue used by glue-based restart strategy when populating glue history. [nargs=0..1] [default: 50]</dd> 
<dt><b>--diffdeclevelchrono</b></dt> 
<dd>Difference in decision level is more than this, perform chonological backtracking instead of non-chronological backtracking. Giving <b>-1</b> means it is never turned on (overrides '--confltochrono <b>-1</b>' in this case). [nargs=0..1] [default: 20]</dd> 
<dt><b>--verbstat</b></dt> 
<dd>Change verbosity of statistics at the end of the solving [0..3] [nargs=0..1] [default: 2]</dd> 
<dt><b>--verbrestart</b></dt> 
<dd>Print more thorough, but different stats [nargs=0..1] [default: 0]</dd> 
<dt><b>--verballrestarts</b></dt> 
<dd>Print a line for every restart [nargs=0..1] [default: 0]</dd> 
<dt><b>--printsol</b>,s</dt> 
<dd>Print assignment if solution is SAT [nargs=0..1] [default: 1]</dd> 
<dt><b>--restartprint</b></dt> 
<dd>Print restart status lines at least every N conflicts [nargs=0..1] [default: 8192]</dd> 
<dt><b>--distill</b></dt> 
<dd>Regularly execute clause distillation [nargs=0..1] [default: 1]</dd> 
<dt><b>--distillbin</b></dt> 
<dd>Regularly execute clause distillation [nargs=0..1] [default: 1]</dd> 
<dt><b>--distillmaxm</b></dt> 
<dd>Maximum number of Mega-bogoprops(~time) to spend on vivifying/distilling long cls by enqueueing and propagating [nargs=0..1] [default: 20]</dd> 
<dt><b>--distillincconf</b></dt> 
<dd>Multiplier for current number of conflicts OTF distill [nargs=0..1] [default: 0.1]</dd> 
<dt><b>--distillminconf</b></dt> 
<dd>Minimum number of conflicts between OTF distill [nargs=0..1] [default: 10000]</dd> 
<dt><b>--distilltier0ratio</b></dt> 
<dd>How much of tier 0 to distill [nargs=0..1] [default: 10]</dd> 
<dt><b>--distilltier1ratio</b></dt> 
<dd>How much of tier 1 to distill [nargs=0..1] [default: 0.03]</dd> 
<dt><b>--distillirredalsoremratio</b></dt> 
<dd>How much of irred to distill when doing also removal [nargs=0..1] [default: 1.2]</dd> 
<dt><b>--distillirrednoremratio</b></dt> 
<dd>How much of irred to distill when doing no removal [nargs=0..1] [default: 1]</dd> 
<dt><b>--distillshuffleeveryn</b></dt> 
<dd>Shuffle to-be-distilled clauses every N cases randomly [nargs=0..1] [default: 3]</dd> 
<dt><b>--distillsort</b></dt> 
<dd>Distill sorting type [nargs=0..1] [default: 1]</dd> 
<dt><b>--renumber</b></dt> 
<dd>Renumber variables to increase CPU cache efficiency [nargs=0..1] [default: 1]</dd> 
<dt><b>--mustconsolidate</b></dt> 
<dd>Always consolidate, even if not useful. This is used for debugging ONLY [nargs=0..1] [default: 0]</dd> 
<dt><b>--savemem</b></dt> 
<dd>Save memory by deallocating variable space after renumbering. Only works if renumbering is active. [nargs=0..1] [default: 1]</dd> 
<dt><b>--mustrenumber</b></dt> 
<dd>Treat all 'renumber' strategies as 'must-renumber' [nargs=0..1] [default: 0]</dd> 
<dt><b>--fullwatchconseveryn</b></dt> 
<dd>Consolidate watchlists fully once every N conflicts. Scheduled during simplification rounds. [nargs=0..1] [default: 4000000]</dd> 
<dt><b>--strmaxt</b></dt> 
<dd>Maximum MBP to spend on distilling long irred cls through watches [nargs=0..1] [default: 20]</dd> 
<dt><b>--implicitmanip</b></dt> 
<dd>Subsume and strengthen implicit clauses with each other [nargs=0..1] [default: 1]</dd> 
<dt><b>--implsubsto</b></dt> 
<dd>Timeout (in bogoprop Millions) of implicit subsumption [nargs=0..1] [default: 100]</dd> 
<dt><b>--implstrto</b></dt> 
<dd>Timeout (in bogoprop Millions) of implicit strengthening [nargs=0..1] [default: 200]</dd> 
<dt><b>--cardfind</b></dt> 
<dd>Find cardinality constraints [nargs=0..1] [default: 0]</dd> 
<dt><b>--sync</b></dt> 
<dd>Sync threads every N conflicts [nargs=0..1] [default: 7000]</dd> 
<dt><b>--clearinter</b></dt> 
<dd>Interrupt threads cleanly, all the time [nargs=0..1] [default: 0]</dd> 
<dt><b>--zero-exit-status</b></dt> 
<dd>Exit with status zero in case the solving has finished without an issue</dd> 
<dt><b>--printtimes</b></dt> 
<dd>Print time it took for each simplification run. If set to 0, logs are easier to compare [nargs=0..1] [default: 1]</dd> 
<dt><b>--maxsccdepth</b></dt> 
<dd>The maximum for scc search depth [nargs=0..1] [default: 10000]</dd> 
<dt><b>--simfrat</b></dt> 
<dd>Simulate FRAT [nargs=0..1] [default: 0]</dd> 
<dt><b>--sampling</b></dt> 
<dd>Sampling vars, separated by comma [nargs=0..1] [default: &quot;&quot;]</dd> 
<dt><b>--onlysampling</b></dt> 
<dd>Print and ban(!) solutions' vars only in 'c ind' or as <b>--sampling</b> '...'</dd> 
<dt><b>--assump</b></dt> 
<dd>Assumptions file [nargs=0..1] [default: &quot;&quot;]</dd> 
<dt><b>--maxmatrixrows</b></dt> 
<dd>Set maximum no. of rows for gaussian matrix. Too large matricesshould bee discarded for reasons of efficiency [nargs=0..1] [default: 2000]</dd> 
<dt><b>--maxmatrixcols</b></dt> 
<dd>Set maximum no. of columns for gaussian matrix. Too large matricesshould bee discarded for reasons of efficiency [nargs=0..1] [default: 1000]</dd> 
<dt><b>--autodisablegauss</b></dt> 
<dd>Automatically disable gauss when performing badly [nargs=0..1] [default: true]</dd> 
<dt><b>--minmatrixrows</b></dt> 
<dd>Set minimum no. of rows for gaussian matrix. Normally, too small matrices are discarded for reasons of efficiency [nargs=0..1] [default: 3]</dd> 
<dt><b>--maxnummatrices</b></dt> 
<dd>Maximum number of matrices to treat. [nargs=0..1] [default: 5]</dd> 
<dt><b>--detachxor</b></dt> 
<dd>Detach and reattach XORs [nargs=0..1] [default: false]</dd> 
<dt><b>--useallmatrixes</b></dt> 
<dd>Force using all matrices [nargs=0..1] [default: false]</dd> 
<dt><b>--detachverb</b></dt> 
<dd>If set, verbosity for XOR detach code is upped, ignoring normal verbosity [nargs=0..1] [default: 0]</dd> 
<dt><b>--gaussusefulcutoff</b></dt> 
<dd>Turn off Gauss if less than this many usefulenss ratio is recorded [nargs=0..1] [default: 0.2]</dd> 
<dt><b>--dumpresult</b></dt> 
<dd>Write solution(s) to this file</dd>
</dl> <h3>Normal run schedules:</h3>
<dl> 
 
<dd>Default schedule: scc-vrepl,sub-impl,breakid,occ-backw-sub-str,occ-clean-implicit,occ-bve,occ-bva,occ-ternary-res,occ-xor,card-find,cl-consolidate,scc-vrepl,renumber,bosphorus,louvain-comms</dd> 
 
<dd>Schedule at startup: sub-impl, occ-backw-sub,scc-vrepl,breakid, occ-bve,occ-xor</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>cryptominisat5</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>cryptominisat5</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info cryptominisat5</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
