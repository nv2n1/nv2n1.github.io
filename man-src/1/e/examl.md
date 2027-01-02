---
title: "examl(1)"
name: "examl"
section: "1"
letter: "e"
url: "/docs/linux/man/1-examl/"
description: "examl – Exascale Maximum Likelihood (ExaML) code for phylogenetic inference examl-AVX - Exascale Maximum Likelihood (ExaML) code for phylogenetic inference using AVX examl-OMP - Exascale Maximum Likelihood (ExaML)..."
---

<p>examl – Exascale Maximum Likelihood (ExaML) code for phylogenetic inference examl-AVX - Exascale Maximum Likelihood (ExaML) code for phylogenetic inference using AVX examl-OMP - Exascale Maximum Likelihood (ExaML) code for phylogenetic inference using OMP examl-OMP-AVX - Exascale Maximum Likelihood (ExaML) code for phylogenetic inference using AVX and OMP</p> <h2>SYNOPSIS</h2>
<pre><code>examl|examl-AVX|examl-OMP|examl-OMP-AVX -s binarySequenceFileName -n outputFileNames -m rateHeterogeneityModel -t userStartingTree|-R binaryCheckpointFile|-g constraintTree -p randomNumberSeed [-np NP] [-a] [-B numberOfMLtreesToSave] [-c numberOfCategories] [-D] [-e likelihoodEpsilon] [-f d|e|E|o|q] [-h] [-i initialRearrangementSetting] [-I quartetCheckpointInterval] [-M] [-r randomQuartetNumber] [-S] [-v] [-w outputDirectory] [-Y quartetGroupingFileName] [--auto-prot=ml|bic|aic|aicc]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-np NP</b></dt> 
<dd>NP is the number of processors to use for MPI. If not specified some hopefully sensible guess is made. <b>This is a specific option of the Debian wrapper in /usr/bin.</b></dd> 
<dt><b>-a</b></dt> 
<dd>use the median for the discrete approximation of the GAMMA model of rate heterogeneity</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-B</b></dt> 
<dd>specify the number of best ML trees to save and print to file</dd> 
<dt><b>-c</b></dt> 
<dd>Specify number of distinct rate catgories for ExaML when modelOfEvolution is set to GTRPSR Individual per-site rates are categorized into numberOfCategories rate categories to accelerate computations.</dd>
<dd>DEFAULT: 25</dd></dl>
<dl> 
<dt><b>-D</b></dt> 
<dd>ML search convergence criterion. This will break off ML searches if the relative Robinson-Foulds distance between the trees obtained from two consecutive lazy SPR cycles is smaller or equal to 1%. Usage recommended for very large datasets in terms of taxa. On trees with more than 500 taxa this will yield execution time improvements of approximately 50% While yielding only slightly worse trees.</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-e</b></dt> 
<dd>set model optimization precision in log likelihood units for final optimization of model parameters</dd>
<dd>DEFAULT: 0.1</dd></dl>
<dl> 
<dt><b>-f</b></dt> 
<dd>select algorithm:</dd> 
<dt>&quot;-f d&quot;: new rapid hill-climbing</dt> 
<dd>DEFAULT: ON</dd>
<dd>&quot;-f e&quot;: compute the likelihood of a bunch of trees passed via <b>-t</b></dd> 
 
<dd>this option will do a quick and dirty optimization without re-optimizng the model parameters for each tree</dd> 
 
<dd>&quot;-f E&quot;: compute the likelihood of a bunch of trees passed via <b>-t</b></dd> 
 
<dd>this option will do a thorough optimization that re-optimizes the model parameters for each tree</dd> 
 
<dd>&quot;-f o&quot;: old and slower rapid hill-climbing without heuristic cutoff</dd> 
 
<dd>&quot;-f q&quot;: fast quartet calculator</dd> 
 
<dd>DEFAULT for &quot;-f&quot;: new rapid hill climbing</dd></dl>
<dl> 
<dt><b>-g</b></dt> 
<dd>Pass a multi-furcating constraint tree to ExaML. The tree needs to contain all taxa of the alignment! When using this option you also need to specify a random number seed via &quot;-p&quot;</dd> 
<dt><b>-h</b></dt> 
<dd>Display this help message.</dd> 
<dt><b>-i</b></dt> 
<dd>Initial rearrangement setting for the subsequent application of topological changes phase</dd> 
<dt><b>-I</b></dt> 
<dd>Set after how many quartet evaluations a new checkpoint will be printed.</dd>
<dd>DEFAULT: 1000</dd></dl>
<dl> 
<dt><b>-m</b></dt> 
<dd>Model of rate heterogeneity</dd>
<dd>select &quot;-m PSR&quot; for the per-site rate category model (this used to be called CAT in RAxML) select &quot;-m GAMMA&quot; for the gamma model of rate heterogeneity with 4 discrete rates</dd></dl>
<dl> 
<dt><b>-M</b></dt> 
<dd>Switch on estimation of individual per-partition branch lengths. Only has effect when used in combination with &quot;-q&quot; Branch lengths for individual partitions will be printed to separate files A weighted average of the branch lengths is computed by using the respective partition lengths</dd>
<dd>DEFAULT: OFF</dd></dl>
<dl> 
<dt><b>-n</b></dt> 
<dd>Specifies the name of the output file.</dd> 
<dt><b>-p</b></dt> 
<dd>Specify a random number seed, required in conjunction with the &quot;-g&quot; option for constraint trees</dd> 
<dt><b>-R</b></dt> 
<dd>read in a binary checkpoint file called ExaML_binaryCheckpoint.RUN_ID_number</dd> 
<dt><b>-r</b></dt> 
<dd>Pass the number of quartets to randomly sub-sample from the possible number of quartets for the given taxon set. Only works in combination with <b>-f</b> q !</dd> 
<dt><b>-s</b></dt> 
<dd>Specify the name of the BINARY alignment data file generated by the parser component</dd> 
<dt><b>-S</b></dt> 
<dd>turn on memory saving option for gappy multi-gene alignments. For large and gappy datasets specify <b>-S</b> to save memory This will produce slightly different likelihood values, may be a bit slower but can reduce memory consumption from 70GB to 19GB on very large and gappy datasets</dd> 
<dt><b>-t</b></dt> 
<dd>Specify a user starting tree file name in Newick format</dd> 
<dt><b>-v</b></dt> 
<dd>Display version information</dd> 
<dt><b>-w</b></dt> 
<dd>FULL (!) path to the directory into which ExaML shall write its output files</dd>
<dd>DEFAULT: current directory</dd></dl>
<dl> 
<dt><b>-Y</b></dt> 
<dd>Pass a quartet grouping file name defining four groups from which to draw quartets The file input format must contain 4 groups in the following form: (Chicken, Human, Loach), (Cow, Carp), (Mouse, Rat, Seal), (Whale, Frog); Only works in combination with <b>-f</b> q !</dd>
</dl>
<p><b>--auto-prot</b>=<i>ml</i>|bic|aic|aicc When using automatic protein model selection you can chose the criterion for selecting these models.</p>
<dl> 
 
<dd>RAxML will test all available prot subst. models except for LG4M, LG4X and GTR-based models, with and without empirical base frequencies. You can chose between ML score based selection and the BIC, AIC, and AICc criteria.</dd> 
 
<dd>DEFAULT: ml</dd>
</dl> <h2>AUTHOR</h2>
<p>Alexandros Stamatakis, Andre J. Aberer, and Alexey Kozlov on February 14 2017.</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
