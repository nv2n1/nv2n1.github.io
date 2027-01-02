---
title: "raxmlHPC-PTHREADS-AVX(1)"
name: "raxmlhpc-pthreads-avx"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raxmlhpc-pthreads-avx/"
description: "raxmlHPC – Randomized Axelerated Maximum Likelihood"
---

<p>raxmlHPC – Randomized Axelerated Maximum Likelihood</p> <h2>SYNOPSIS</h2>
<pre><code>raxmlHPC [-SSE3|-AVX|-PTHREADS|-PTHREADS-SSE3|-PTHREADS-AVX|-HYBRID|-HYBRID-SSE3|HYBRID-AVX] -s sequenceFileName -n outputFileName -m substitutionModel [-a weightFileName] [-A secondaryStructureSubstModel] [-b bootstrapRandomNumberSeed] [-B wcCriterionThreshold] [-c numberOfCategories] [-C] [-d] [-D] [-e likelihoodEpsilon] [-E excludeFileName] [-f a|A|b|B|c|C|d|D|e|E|F|g|G|h|H|i|I|j|J|k|m|n|N|o|p|P|q|r|R|s|S|t|T|u|v|V|w|W|x|y] [-F] [-g groupingFileName] [-G placementThreshold] [-h] [-H] [-i initialRearrangementSetting] [-I autoFC|autoMR|autoMRE|autoMRE_IGN] [-j] [-J MR|MR_DROP|MRE|STRICT|STRICT_DROP|T_&lt;PERCENT&gt;] [-k] [-K] [-L MR|MRE|T_&lt;PERCENT&gt;] [-M] [-o outGroupName1[,outGroupName2[,...]]][-O] [-p parsimonyRandomSeed] [-P proteinModel] [-q multipleModelFileName] [-r binaryConstraintTree] [-R binaryModelParamFile] [-S secondaryStructureFile] [-t userStartingTree] [-T numberOfThreads] [-u] [-U] [-v] [-V] [-w outputDirectory] [-W slidingWindowSize] [-x rapidBootstrapRandomNumberSeed] [-X] [-y] [-Y quartetGroupingFileName|ancestralSequenceCandidatesFileName] [-z multipleTreesFile] [-#|-N numberOfRuns|autoFC|autoMR|autoMRE|autoMRE_IGN] [--mesquite][--silent][--no-seq-check][--no-bfgs] [--asc-corr=stamatakis|felsenstein|lewis] [--flag-check][--auto-prot=ml|bic|aic|aicc] [--epa-keep-placements=number][--epa-accumulated-threshold=threshold] [--epa-prob-threshold=threshold] [--JC69][--K80][--HKY85] [--bootstop-perms=number] [--quartets-without-replacement] [---without-replacement] [--print-identical-sequences]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Specify a column weight file name to assign individual weights to each column of the alignment. Those weights must be integers separated by any type and number of whitespaces whithin a separate file, see file &quot;example_weights&quot; for an example.</dd> 
<dt><b>-A</b></dt> 
<dd>Specify one of the secondary structure substitution models implemented in RAxML. The same nomenclature as in the PHASE manual is used, available models: S6A, S6B, S6C, S6D, S6E, S7A, S7B, S7C, S7D, S7E, S7F, S16, S16A, S16B</dd>
<dd>DEFAULT: 16-state GTR model (S16)</dd></dl>
<dl> 
<dt><b>-b</b></dt> 
<dd>Specify an integer number (random seed) and turn on bootstrapping</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-B</b></dt> 
<dd>specify a floating point number between 0.0 and 1.0 that will be used as cutoff threshold for the MR-based bootstopping criteria. The recommended setting is 0.03.</dd>
<dd>DEFAULT: 0.03 (recommended empirically determined setting)</dd></dl>
<dl> 
<dt><b>-c</b></dt> 
<dd>Specify number of distinct rate catgories for RAxML when model of rate heterogeneity is set to CAT Individual per-site rates are categorized into numberOfCategories rate categories to accelerate computations.</dd>
<dd>DEFAULT: 25</dd></dl>
<dl> 
<dt><b>-C</b></dt> 
<dd>Enable verbose output for the &quot;-L&quot; and &quot;-f i&quot; options. This will produce more, as well as more verbose output files</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-d</b></dt> 
<dd>start ML optimization from random starting tree</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-D</b></dt> 
<dd>ML search convergence criterion. This will break off ML searches if the relative Robinson-Foulds distance between the trees obtained from two consecutive lazy SPR cycles is smaller or equal to 1%. Usage recommended for very large datasets in terms of taxa. On trees with more than 500 taxa this will yield execution time improvements of approximately 50% While yielding only slightly worse trees.</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-e</b></dt> 
<dd>set model optimization precision in log likelihood units for final optimization of tree topology</dd> 
<dt>DEFAULT: 0.1</dt> 
<dd>for models not using proportion of invariant sites estimate</dd>
<dd>0.001 for models using proportion of invariant sites estimate</dd></dl>
<dl> 
<dt><b>-E</b></dt> 
<dd>specify an exclude file name, that contains a specification of alignment positions you wish to exclude. Format is similar to Nexus, the file shall contain entries like &quot;100-200 300-400&quot;, to exclude a single column write, e.g., &quot;100-100&quot;, if you use a mixed model, an appropriately adapted model file will be written.</dd> 
<dt><b>-f</b></dt> 
<dd>select algorithm:</dd>
<dd><b>-f a</b>: rapid Bootstrap analysis and search for best-scoring ML tree in one program run</dd> 
 
<dd><b>-f A</b>: compute marginal ancestral states on a ROOTED reference tree provided with &quot;-t&quot;</dd> 
 
<dd><b>-f b</b>: draw bipartition information on a tree provided with &quot;-t&quot; based on multiple trees (e.g., from a bootstrap) in a file specified by &quot;-z&quot;</dd> 
 
<dd><b>-f B</b>: optimize br-len scaler and other model parameters (GTR, alpha, etc.) on a tree provided with &quot;-t&quot;. The tree needs to contain branch lengths. The branch lengths will not be optimized, just scaled by a single common value.</dd> 
 
<dd><b>-f c</b>: check if the alignment can be properly read by RAxML <b>-f C</b>: ancestral sequence test for Jiajie, users will also need to provide a list of taxon names via <b>-Y</b> separated by whitespaces <b>-f d</b>: new rapid hill-climbing</dd> 
 
<dd>DEFAULT: ON</dd> 
 
<dd><b>-f D</b>: rapid hill-climbing with RELL bootstraps</dd> 
 
<dd><b>-f e</b>: optimize model+branch lengths for given input tree under GAMMA/GAMMAI only</dd> 
 
<dd><b>-f E</b>: execute very fast experimental tree search, at present only for testing</dd> 
 
<dd><b>-f F</b>: execute fast experimental tree search, at present only for testing</dd> 
 
<dd><b>-f g</b>: compute per site log Likelihoods for one or more trees passed via</dd> 
 
<dd><b>-z</b> and write them to a file that can be read by CONSEL. The model parameters will be estimated on the first tree only!</dd> 
 
<dd><b>-f G</b>: compute per site log Likelihoods for one or more trees passed via &quot;-z&quot; and write them to a file that can be read by CONSEL. The model parameters will be re-estimated for each tree</dd> 
 
<dd><b>-f h</b>: compute log likelihood test (SH-test) between best tree passed via &quot;-t&quot; and a bunch of other trees passed via &quot;-z&quot; The model parameters will be estimated on the first tree only!</dd> 
 
<dd><b>-f H</b>: compute log likelihood test (SH-test) between best tree passed via &quot;-t&quot; and a bunch of other trees passed via &quot;-z&quot; The model parameters will be re-estimated for each tree</dd> 
 
<dd><b>-f i</b>: calculate IC and TC scores (Salichos and Rokas 2013) on a tree provided with &quot;-t&quot; based on multiple trees (e.g., from a bootstrap) in a file specified by &quot;-z&quot;</dd> 
 
<dd><b>-f I</b>: a simple tree rooting algorithm for unrooted trees. It roots the tree by rooting it at the branch that best balances the subtree lengths (sum over branches in the subtrees) of the left and right subtree. A branch with an optimal balance does not always exist! You need to specify the tree you want to root via &quot;-t&quot;.</dd> 
 
<dd><b>-f j</b>: generate a bunch of bootstrapped alignment files from an original alignment file. You need to specify a seed with &quot;-b&quot; and the number of replicates with &quot;-#&quot;</dd> 
 
<dd><b>-f J</b>: Compute SH-like support values on a given tree passed via &quot;-t&quot;.</dd> 
 
<dd><b>-f k</b>: Fix long branch lengths in partitioned data sets with missing data using the branch length stealing algorithm. This option only works in conjunction with &quot;-t&quot;, &quot;-M&quot;, and &quot;-q&quot;. It will print out a tree with shorter branch lengths, but having the same likelihood score.</dd> 
 
<dd><b>-f m</b>: compare bipartitions between two bunches of trees passed via &quot;-t&quot; and &quot;-z&quot; respectively. This will return the Pearson correlation between all bipartitions found in the two tree files. A file called RAxML_bipartitionFrequencies.outpuFileName will be printed that contains the pair-wise bipartition frequencies of the two sets</dd> 
 
<dd><b>-f n</b>: compute the log likelihood score of all trees contained in a tree file provided by &quot;-z&quot; under GAMMA or GAMMA+P-Invar. The model parameters will be estimated on the first tree only!</dd> 
 
<dd><b>-f N</b>: compute the log likelihood score of all trees contained in a tree file provided by &quot;-z&quot; under GAMMA or GAMMA+P-Invar. The model parameters will be re-estimated for each tree</dd> 
 
<dd><b>-f o</b>: old and slower rapid hill-climbing without heuristic cutoff</dd> 
 
<dd><b>-f p</b>: perform pure stepwise MP addition of new sequences to an incomplete starting tree and exit</dd> 
 
<dd><b>-f P</b>: perform a phylogenetic placement of sub trees specified in a file passed via &quot;-z&quot; into a given reference tree in which these subtrees are contained that is passed via &quot;-t&quot; using the evolutionary placement algorithm.</dd> 
 
<dd><b>-f q</b>: fast quartet calculator</dd> 
 
<dd><b>-f r</b>: compute pairwise Robinson-Foulds (RF) distances between all pairs of trees in a tree file passed via &quot;-z&quot; if the trees have node labales represented as integer support values the program will also compute two flavors of the weighted Robinson-Foulds (WRF) distance</dd> 
 
<dd><b>-f R</b>: compute all pairwise Robinson-Foulds (RF) distances between a large reference tree passed via &quot;-t&quot; and many smaller trees (that must have a subset of the taxa of the large tree) passed via &quot;-z&quot;. This option is intended for checking the plausibility of very large phylogenies that can not be inspected visually any more.</dd> 
 
<dd><b>-f s</b>: split up a multi-gene partitioned alignment into the respective subalignments</dd> 
 
<dd><b>-f S</b>: compute site-specific placement bias using a leave one out test inspired by the evolutionary placement algorithm</dd> 
 
<dd><b>-f t</b>: do randomized tree searches on one fixed starting tree</dd> 
 
<dd><b>-f T</b>: do final thorough optimization of ML tree from rapid bootstrap search in stand-alone mode</dd> 
 
<dd><b>-f u</b>: execute morphological weight calibration using maximum likelihood, this will return a weight vector. you need to provide a morphological alignment and a reference tree via &quot;-t&quot;</dd> 
 
<dd><b>-f v</b>: classify a bunch of environmental sequences into a reference tree using thorough read insertions you will need to start RAxML with a non-comprehensive reference tree and an alignment containing all sequences (reference + query)</dd> 
 
<dd><b>-f V</b>: classify a bunch of environmental sequences into a reference tree using thorough read insertions you will need to start RAxML with a non-comprehensive reference tree and an alignment containing all sequences (reference + query)</dd> 
 
<dd>WARNING: this is a test implementation for more efficient handling of multi-gene/whole-genome datasets!</dd> 
 
<dd><b>-f w</b>: compute ELW test on a bunch of trees passed via &quot;-z&quot;. The model parameters will be estimated on the first tree only!</dd> 
 
<dd><b>-f W</b>: compute ELW test on a bunch of trees passed via &quot;-z&quot;. The model parameters will be re-estimated for each tree</dd> 
 
<dd><b>-f x</b>: compute pair-wise ML distances, ML model parameters will be estimated on an MP starting tree or a user-defined tree passed via &quot;-t&quot;, only allowed for GAMMA-based models of rate heterogeneity</dd> 
 
<dd><b>-f y</b>: classify a bunch of environmental sequences into a reference tree using parsimony you will need to start RAxML with a non-comprehensive reference tree and an alignment containing all sequences (reference + query)</dd> 
 
<dd>DEFAULT for <b>-f</b>: new rapid hill climbing</dd></dl>
<dl> 
<dt><b>-F</b></dt> 
<dd>enable ML tree searches under CAT model for very large trees without switching to GAMMA in the end (saves memory). This option can also be used with the GAMMA models in order to avoid the thorough optimization of the best-scoring ML tree in the end.</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-g</b></dt> 
<dd>specify the file name of a multifurcating constraint tree this tree does not need to be comprehensive, i.e. must not contain all taxa</dd> 
<dt><b>-G</b></dt> 
<dd>enable the ML-based evolutionary placement algorithm heuristics by specifiyng a threshold value (fraction of insertion branches to be evaluated using slow insertions under ML).</dd> 
<dt><b>-h</b></dt> 
<dd>Display this help message.</dd> 
<dt><b>-H</b></dt> 
<dd>Disable pattern compression.</dd>
<dd>DEFAULT: ON</dd></dl>
<dl> 
<dt><b>-i</b></dt> 
<dd>Initial rearrangement setting for the subsequent application of topological changes phase</dd> 
<dt><b>-I</b> a posteriori bootstopping analysis. Use:</dt> 

<dd><b>-I autoFC</b> for the frequency-based criterion</dd> 
 
<dd><b>-I autoMR</b> for the majority-rule consensus tree criterion</dd> 
 
<dd><b>-I autoMRE</b> for the extended majority-rule consensus tree criterion</dd> 
 
<dd><b>-I autoMRE_IGN</b> for metrics similar to MRE, but include bipartitions under the threshold whether they are compatible or not. This emulates MRE but is faster to compute.</dd> 
 
<dd>You also need to pass a tree file containing several bootstrap replicates via &quot;-z&quot;</dd></dl>
<dl> 
<dt><b>-j</b></dt> 
<dd>Specifies that intermediate tree files shall be written to file during the standard ML and BS tree searches.</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-J</b></dt> 
<dd>Compute majority rule consensus tree with &quot;-J MR&quot; or extended majority rule consensus tree with &quot;-J MRE&quot; or strict consensus tree with &quot;-J STRICT&quot;. For a custom consensus threshold &gt;= 50%, specify T_&lt;NUM&gt;, where 100 &gt;= NUM &gt;= 50. Options &quot;-J STRICT_DROP&quot; and &quot;-J MR_DROP&quot; will execute an algorithm that identifies dropsets which contain rogue taxa as proposed by Pattengale et al. in the paper &quot;Uncovering hidden phylogenetic consensus&quot;. You will also need to provide a tree file containing several UNROOTED trees via &quot;-z&quot;</dd> 
<dt><b>-k</b></dt> 
<dd>Specifies that bootstrapped trees should be printed with branch lengths. The bootstraps will run a bit longer, because model parameters will be optimized at the end of each run under GAMMA or GAMMA+P-Invar respectively.</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-K</b></dt> 
<dd>Specify one of the multi-state substitution models (max 32 states) implemented in RAxML. Available models are: ORDERED, MK, GTR</dd>
<dd>DEFAULT: GTR model</dd></dl>
<dl> 
<dt><b>-L</b></dt> 
<dd>Compute consensus trees labelled by IC supports and the overall TC value as proposed in Salichos and Rokas 2013. Compute a majority rule consensus tree with &quot;-L MR&quot; or an extended majority rule consensus tree with &quot;-L MRE&quot;. For a custom consensus threshold &gt;= 50%, specify &quot;-L T_&lt;NUM&gt;&quot;, where 100 &gt;= NUM &gt;= 50. You will of course also need to provide a tree file containing several UNROOTED trees via &quot;-z&quot;!</dd> 
<dt><b>-m</b></dt> 
<dd>Model of Binary (Morphological), Nucleotide, Multi-State, or Amino Acid Substitution:</dd>
<dd>BINARY:</dd></dl>
<dl> 
<dt>&quot;-m BINCAT[X]&quot;</dt> 
<dd>: Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated automatically under BINGAMMA, depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m BINCATI[X]&quot;</dt> 
<dd>: Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated automatically under BINGAMMAI, depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m ASC_BINCAT[X]&quot;</dt> 
<dd>: Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated automatically under BINGAMMA, depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies. The ASC prefix will correct the likelihood for ascertainment bias.</dd> 
<dt>&quot;-m BINGAMMA[X]&quot;</dt> 
<dd>: GAMMA model of rate heterogeneity (alpha parameter will be estimated).</dd>
<dd>With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd></dl>
<dl> 
<dt>&quot;-m ASC_BINGAMMA[X]&quot; : GAMMA model of rate heterogeneity (alpha parameter will be estimated).</dt> 
<dd>The ASC prefix will correct the likelihood for ascertainment bias. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m BINGAMMAI[X]&quot;</dt> 
<dd>: Same as BINGAMMA, but with estimate of proportion of invariable sites.</dd>
<dd>With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
 
<dd>NUCLEOTIDES:</dd></dl>
<dl> 
<dt>&quot;-m GTRCAT[X]&quot;</dt> 
<dd>: GTR + Optimization of substitution rates + Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated under GTRGAMMA, depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m GTRCATI[X]&quot;</dt> 
<dd>: GTR + Optimization of substitution rates + Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated under GTRGAMMAI, depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m ASC_GTRCAT[X]&quot;</dt> 
<dd>: GTR + Optimization of substitution rates + Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated under GTRGAMMA, depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies. The ASC prefix will correct the likelihood for ascertainment bias.</dd> 
<dt>&quot;-m GTRGAMMA[X]&quot;</dt> 
<dd>: GTR + Optimization of substitution rates + GAMMA model of rate</dd> 
<dt>heterogeneity (alpha parameter will be estimated).</dt> 
<dd>With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m ASC_GTRGAMMA[X]&quot; : GTR + Optimization of substitution rates + GAMMA model of rate</dt> 
<dd>heterogeneity (alpha parameter will be estimated). The ASC prefix will correct the likelihood for ascertainment bias. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m GTRGAMMAI[X]&quot;</dt> 
<dd>: Same as GTRGAMMA, but with estimate of proportion of invariable sites.</dd>
<dd>With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
 
<dd>MULTI-STATE:</dd></dl>
<dl> 
<dt>&quot;-m MULTICAT[X]&quot;</dt> 
<dd>: Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated automatically under MULTIGAMMA, depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m MULTICATI[X]&quot;</dt> 
<dd>: Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated automatically under MULTIGAMMAI, depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m ASC_MULTICAT[X]&quot;</dt> 
<dd>: Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated automatically under MULTIGAMMA, depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies. The ASC prefix will correct the likelihood for ascertainment bias.</dd> 
<dt>&quot;-m MULTIGAMMA[X]&quot;</dt> 
<dd>: GAMMA model of rate heterogeneity (alpha parameter will be estimated).</dd>
<dd>With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd></dl>
<dl> 
<dt>&quot;-m ASC_MULTIGAMMA[X]&quot; : GAMMA model of rate heterogeneity (alpha parameter will be estimated).</dt> 
<dd>The ASC prefix will correct the likelihood for ascertainment bias. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m MULTIGAMMAI[X]&quot;</dt> 
<dd>: Same as MULTIGAMMA, but with estimate of proportion of invariable sites.</dd>
<dd>With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
 
<dd>You can use up to 32 distinct character states to encode multi-state regions, they must be used in the following order: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V i.e., if you have 6 distinct character states you would use 0, 1, 2, 3, 4, 5 to encode these. The substitution model for the multi-state regions can be selected via the &quot;-K&quot; option</dd> 
 
<dd>AMINO ACIDS:</dd></dl>
<dl> 
<dt>&quot;-m PROTCATmatrixName[F|X]&quot;</dt> 
<dd>: specified AA matrix + Optimization of substitution rates + Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated automatically under PROTGAMMAmatrixName[F|X], depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m PROTCATImatrixName[F|X]&quot;</dt> 
<dd>: specified AA matrix + Optimization of substitution rates + Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated automatically under PROTGAMMAImatrixName[F|X], depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m ASC_PROTCATmatrixName[F|X]&quot;</dt> 
<dd>: specified AA matrix + Optimization of substitution rates + Optimization of site-specific</dd> 
<dt>evolutionary rates which are categorized into numberOfCategories distinct</dt> 
<dd>rate categories for greater computational efficiency. Final tree might be evaluated automatically under PROTGAMMAmatrixName[F|X], depending on the tree search option. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies. The ASC prefix will correct the likelihood for ascertainment bias.</dd> 
<dt>&quot;-m PROTGAMMAmatrixName[F|X]&quot;</dt> 
<dd>: specified AA matrix + Optimization of substitution rates + GAMMA model of rate</dd> 
<dt>heterogeneity (alpha parameter will be estimated).</dt> 
<dd>With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m ASC_PROTGAMMAmatrixName[F|X]&quot; : specified AA matrix + Optimization of substitution rates + GAMMA model of rate</dt> 
<dd>heterogeneity (alpha parameter will be estimated). The ASC prefix will correct the likelihood for ascertainment bias. With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
<dt>&quot;-m PROTGAMMAImatrixName[F|X]&quot;</dt> 
<dd>: Same as PROTGAMMAmatrixName[F|X], but with estimate of proportion of invariable sites.</dd>
<dd>With the optional &quot;X&quot; appendix you can specify a ML estimate of base frequencies.</dd> 
 
<dd>Available AA substitution models: DAYHOFF, DCMUT, JTT, MTREV, WAG, RTREV, CPREV, VT, BLOSUM62, MTMAM, LG, MTART, MTZOA, PMB, HIVB, HIVW, JTTDCMUT, FLU, STMTREV, DUMMY, DUMMY2, AUTO, LG4M, LG4X, PROT_FILE, GTR_UNLINKED, GTR With the optional &quot;F&quot; appendix you can specify if you want to use empirical base frequencies. AUTOF and AUTOX are not supported any more, if you specify AUTO it will test prot subst. models with and without empirical base frequencies now! Please note that for partitioned models you can in addition specify the per-gene AA model in the partition file (see manual for details). Also note that if you estimate AA GTR parameters on a partitioned dataset, they will be linked (estimated jointly) across all partitions to avoid over-parametrization</dd></dl>
<dl> 
<dt><b>-M</b></dt> 
<dd>Switch on estimation of individual per-partition branch lengths. Only has effect when used in combination with &quot;-q&quot; Branch lengths for individual partitions will be printed to separate files A weighted average of the branch lengths is computed by using the respective partition lengths</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-n</b></dt> 
<dd>Specifies the name of the output file.</dd> 
<dt><b>-o</b></dt> 
<dd>Specify the name of a single outgroup or a comma-separated list of outgroups, eg &quot;-o Rat&quot; or &quot;-o Rat,Mouse&quot;, in case that multiple outgroups are not monophyletic the first name in the list will be selected as outgroup, don't leave spaces between taxon names!</dd> 
<dt><b>-O</b></dt> 
<dd>Disable check for completely undetermined sequence in alignment. The program will not exit with an error message when &quot;-O&quot; is specified.</dd>
<dd>DEFAULT: check enabled</dd></dl>
<dl> 
<dt><b>-p</b></dt> 
<dd>Specify a random number seed for the parsimony inferences. This allows you to reproduce your results and will help me debug the program.</dd> 
<dt><b>-P</b></dt> 
<dd>Specify the file name of a user-defined AA (Protein) substitution model. This file must contain 420 entries, the first 400 being the AA substitution rates (this must be a symmetric matrix) and the last 20 are the empirical base frequencies</dd> 
<dt><b>-q</b></dt> 
<dd>Specify the file name which contains the assignment of models to alignment partitions for multiple models of substitution. For the syntax of this file please consult the manual.</dd> 
<dt><b>-r</b></dt> 
<dd>Specify the file name of a binary constraint tree. this tree does not need to be comprehensive, i.e. must not contain all taxa</dd> 
<dt><b>-R</b></dt> 
<dd>Specify the file name of a binary model parameter file that has previously been generated with RAxML using the <b>-f</b> e tree evaluation option. The file name should be: RAxML_binaryModelParameters.runID</dd> 
<dt><b>-s</b></dt> 
<dd>Specify the name of the alignment data file in PHYLIP format</dd> 
<dt><b>-S</b></dt> 
<dd>Specify the name of a secondary structure file. The file can contain &quot;.&quot; for alignment columns that do not form part of a stem and characters &quot;()&lt;&gt;[]{}&quot; to define stem regions and pseudoknots</dd> 
<dt><b>-t</b></dt> 
<dd>Specify a user starting tree file name in Newick format</dd> 
<dt><b>-T</b></dt> 
<dd>PTHREADS VERSION ONLY! Specify the number of threads you want to run. Make sure to set &quot;-T&quot; to at most the number of CPUs you have on your machine, otherwise, there will be a huge performance decrease!</dd> 
<dt><b>-u</b></dt> 
<dd>use the median for the discrete approximation of the GAMMA model of rate heterogeneity</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-U</b></dt> 
<dd>Try to save memory by using SEV-based implementation for gap columns on large gappy alignments The technique is described here: http://www.biomedcentral.com/1471-2105/12/470 This will only work for DNA and/or PROTEIN data and only with the SSE3 or AVX-vextorized version of the code.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version information</dd> 
<dt><b>-V</b></dt> 
<dd>Disable rate heterogeneity among sites model and use one without rate heterogeneity instead. Only works if you specify the CAT model of rate heterogeneity.</dd>
<dd>DEFAULT: use rate heterogeneity</dd></dl>
<dl> 
<dt><b>-w</b></dt> 
<dd>FULL (!) path to the directory into which RAxML shall write its output files</dd>
<dd>DEFAULT: current directory</dd></dl>
<dl> 
<dt><b>-W</b></dt> 
<dd>Sliding window size for leave-one-out site-specific placement bias algorithm only effective when used in combination with &quot;-f S&quot;</dd>
<dd>DEFAULT: 100 sites</dd></dl>
<dl> 
<dt><b>-x</b></dt> 
<dd>Specify an integer number (random seed) and turn on rapid bootstrapping CAUTION: unlike in version 7.0.4 RAxML will conduct rapid BS replicates under the model of rate heterogeneity you specified via &quot;-m&quot; and not by default under CAT</dd> 
<dt><b>-X</b></dt> 
<dd>Same as the &quot;-y&quot; option below, however the parsimony search is more superficial. RAxML will only do a randomized stepwise addition order parsimony tree reconstruction without performing any additional SPRs. This may be helpful for very broad whole-genome datasets, since this can generate topologically more different starting trees.</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-y</b></dt> 
<dd>If you want to only compute a parsimony starting tree with RAxML specify &quot;-y&quot;, the program will exit after computation of the starting tree</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-Y</b></dt> 
<dd>Pass a quartet grouping file name defining four groups from which to draw quartets The file input format must contain 4 groups in the following form: (Chicken, Human, Loach), (Cow, Carp), (Mouse, Rat, Seal), (Whale, Frog); Only works in combination with <b>-f</b> q !</dd> 
<dt><b>-z</b></dt> 
<dd>Specify the file name of a file containing multiple trees e.g. from a bootstrap that shall be used to draw bipartition values onto a tree provided with &quot;-t&quot;, It can also be used to compute per site log likelihoods in combination with &quot;-f g&quot; and to read a bunch of trees for a couple of other options (&quot;-f h&quot;, &quot;-f m&quot;, &quot;-f n&quot;).</dd> 
<dt>-#|-N</dt> 
<dd>Specify the number of alternative runs on distinct starting trees In combination with the &quot;-b&quot; option, this will invoke a multiple boostrap analysis Note that &quot;-N&quot; has been added as an alternative since &quot;-#&quot; sometimes caused problems with certain MPI job submission systems, since &quot;-#&quot; is often used to start comments. If you want to use the bootstopping criteria specify &quot;-# autoMR&quot; or &quot;-# autoMRE&quot; or &quot;-# autoMRE_IGN&quot; for the majority-rule tree based criteria (see <b>-I</b> option) or &quot;-# autoFC&quot; for the frequency-based criterion. Bootstopping will only work in combination with &quot;-x&quot; or &quot;-b&quot;</dd>
<dd>DEFAULT: 1 single analysis</dd></dl>
<p><b>--mesquite</b> Print output files that can be parsed by Mesquite.</p>
<dl> 
 
<dd>DEFAULT: Off</dd>
</dl>
<p><b>--silent</b> Disables printout of warnings related to identical sequences and entirely undetermined sites in the alignment</p>
<dl> 
 
<dd>DEFAULT: Off</dd>
</dl>
<dl> 
<dt><b>--no-seq-check</b> Disables checking the input MSA for identical sequences and entirely undetermined sites.</dt> 
<dd>Enabling this option may save time, in particular for large phylogenomic alignments. Before using this, make sure to check the alignment using the &quot;-f c&quot; option!</dd>
<dd>DEFAULT: Off</dd></dl>
<p><b>--no-bfgs</b> Disables automatic usage of BFGS method to optimize GTR rates on unpartitioned DNA datasets</p>
<dl> 
 
<dd>DEFAULT: BFGS on</dd>
</dl>
<p><b>--asc-corr</b> Specify the type of ascertainment bias correction you wish to use. There are 3</p>
<dl> 
 
<dd>types available: <b>--asc-corr</b>=<i>lewis</i>: the standard correction by Paul Lewis <b>--asc-corr</b>=<i>felsenstein</i>: a correction introduced by Joe Felsenstein that allows one to explicitly specify</dd> 
 
<dd>the number of invariable sites (if known) one wants to correct for.</dd>
</dl>
<dl> 
<dt><b>--asc-corr</b>=<i>stamatakis</i>: a correction introduced by myself that allows one to explicitly specify</dt> 
<dd>the number of invariable sites for each character (if known) one wants to correct for.</dd>
</dl>
<p><b>--flag-check</b> When using this option, RAxML will only check if all command line flags specified are available and then exit</p>
<dl> 
 
<dd>with a message listing all invalid command line flags or with a message stating that all flags are valid.</dd>
</dl>
<p><b>--auto-prot</b>=<i>ml</i>|bic|aic|aicc When using automatic protein model selection you can chose the criterion for selecting these models.</p>
<dl> 
 
<dd>RAxML will test all available prot subst. models except for LG4M, LG4X and GTR-based models, with and without empirical base frequencies. You can chose between ML score based selection and the BIC, AIC, and AICc criteria.</dd> 
 
<dd>DEFAULT: ml</dd>
</dl>
<p><b>--epa-keep-placements</b>=<i>number</i> specify the number of potential placements you want to keep for each read in the EPA algorithm.</p>
<dl> 
 
<dd>Note that, the actual values printed will also depend on the settings for <b>--epa-prob-threshold</b>=<i>threshold</i> !</dd> 
 
<dd>DEFAULT: 7</dd>
</dl>
<p><b>--epa-prob-threshold</b>=<i>threshold</i> specify a percent threshold for including potential placements of a read depending on the</p>
<dl> 
 
<dd>maximum placement weight for this read. If you set this value to 0.01 placements that have a placement weight of 1 per cent of the maximum placement will still be printed to file if the setting of <b>--epa-keep-placements</b> allows for it</dd> 
 
<dd>DEFAULT: 0.01</dd>
</dl>
<p><b>--epa-accumulated-threshold</b>=<i>threshold</i> specify an accumulated likelihood weight threshold for which different placements of read are printed</p>
<dl> 
 
<dd>to file. Placements for a read will be printed until the sum of their placement weights has reached the threshold value. Note that, this option can neither be used in combination with <b>--epa-prob-threshold</b> nor with <b>--epa-keep-placements</b>!</dd>
</dl>
<p><b>--JC69</b> specify that all DNA partitions will evolve under the Jukes-Cantor model, this overrides all other model specifications for DNA partitions.</p>
<dl> 
 
<dd>DEFAULT: Off</dd>
</dl>
<p><b>--K80</b> specify that all DNA partitions will evolve under the K80 model, this overrides all other model specifications for DNA partitions.</p>
<dl> 
 
<dd>DEFAULT: Off</dd>
</dl>
<p><b>--HKY85</b> specify that all DNA partitions will evolve under the HKY85 model, this overrides all other model specifications for DNA partitions.</p>
<dl> 
 
<dd>DEFAULT: Off</dd>
</dl>
<p><b>--bootstop-perms</b>=<i>number</i> specify the number of permutations to be conducted for the bootstopping/bootstrap convergence test.</p>
<dl> 
 
<dd>The allowed minimum number is 100!</dd> 
 
<dd>DEFAULT: 100</dd>
</dl>
<p><b>--quartets-without-replacement</b> specify that quartets are randomly subsampled, but without replacement.</p>
<dl> 
 
<dd>DEFAULT: random sampling with replacements</dd>
</dl>
<p><b>--print-identical-sequences</b> specify that RAxML shall automatically generate a .reduced alignment with all</p>
<dl> 
 
<dd>undetermined columns removed, but without removing exactly identical sequences</dd> 
 
<dd>DEFAULT: identical sequences will also be removed in the .reduced file</dd>
</dl> <h2>See also</h2>
<p>Please also consult the RAxML-manual.</p>
<p>Please report bugs via the RAxML google group! Please send us all input files, the exact invocation, details of the HW and operating system, as well as all error messages printed to screen.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
<p>The code itself was written by Alexandros Stamatakis.</p>
<p>With greatly appreciated code contributions by:</p>
<dl> 
 
<dd>Andre Aberer (HITS)</dd> 
 
<dd>Simon Berger (HITS)</dd> 
 
<dd>Alexey Kozlov (HITS)</dd> 
 
<dd>Kassian Kobert (HITS)</dd> 
 
<dd>David Dao (KIT and HITS)</dd> 
 
<dd>Sarah Lutteropp (KIT and HITS)</dd> 
 
<dd>Nick Pattengale (Sandia)</dd> 
 
<dd>Wayne Pfeiffer (SDSC)</dd> 
 
<dd>Akifumi S. Tanabe (NRIFS)</dd> 
 
<dd>Charlie Taylor (UF)</dd>
</dl>
