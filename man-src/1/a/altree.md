---
title: "altree(1)"
name: "altree"
section: "1"
letter: "a"
url: "/docs/linux/man/1-altree/"
description: "altree – Association and Localisation tests using phylogenetic Trees"
---

<p>altree – Association and Localisation tests using phylogenetic Trees</p> <h2>SYNOPSIS</h2>
<p>altree [options]</p><pre><code> Options:
    --version        program version
    --short-help|h   brief help message
    --help           help message with options descriptions
    --man            full documentation
    --association|a  perform the association test
    --s-localisation|l   perform the localisation using the S character
    --first-input-file|i result_file from phylogeny reconstruction programs
    --second-input-file|j file containing the nb of cases/controls carrying an haplotype
    --output-file|o output_file
    --data-type|t DNA|SNP
    --data-qual|q qualitative|quantitative
    --outgroup outgroup_name
    --remove-outgroup 
    --tree-building-program|p phylip|paup|paml
    --splitmode|s nosplit|chi2split
    --no-prolongation
    --chi2-threshold|n value
    --permutations|r number
    --number-of-trees-to-analyse number
    --tree-to-analyse number
    --s-site-number number
    --s-site-characters ancestral state -&gt; derived state
    --co-evo|e simple|double
    --print-tree 
    --anc-seq ancestral sequence (only with phylip)
    --nb-files number of input files to analyse (only for association test)</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the program version and exits.</dd> 
<dt><b>--short-help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a help message with options descriptions and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--association|a</b></dt> 
<dd>Perform the association test</dd> 
<dt><b>--s-localisation|l</b></dt> 
<dd>Localise the susceptibility locus using the &quot;S-character method&quot;</dd> 
<dt><b>--first-input-file|i</b> <i>result_file</i></dt> 
<dd>Input file 1 (paup, phylip or paml results file). If several input files are analysed, their names must be separated by colons. Example: input1:input2 etc</dd> 
<dt><b>--second-input-file|j</b> <i>correspond_file</i></dt> 
<dd>Input file 2, default <i>correspond.txt</i>. The number of input file 2 must be the same as the number of input file 1. The name of the different input file 2 must be separated by colons</dd> 
<dt><b>--output-file|o</b> <i>outfile</i></dt> 
<dd>Output file</dd> 
<dt><b>--data-type|t</b> &quot;DNA&quot;|&quot;SNP&quot;</dt> 
<dd>Type of data: DNA (ATGCU) or SNP (0-1)</dd> 
<dt><b>--data-qual|q</b> &quot;qualitative&quot;|&quot;quantitative&quot;</dt> 
<dd>Analyse qualitative (case/control) or quantitative data</dd> 
<dt><b>--outgroup</b> outgroup</dt> 
<dd>Root the tree with this outgroup</dd> 
<dt><b>--remove-outgroup</b></dt> 
<dd>Remove the outgroup of the tree before performing the tests</dd> 
<dt><b>--tree-building-program|p</b> &quot;phylip&quot;|&quot;paup&quot;|&quot;paml&quot;</dt> 
<dd>Phylogeny reconstruction program</dd> 
<dt><b>--splitmode|s</b> &quot;nosplit&quot;|&quot;chi2split&quot;</dt> 
<dd>how tests are performed from a level to another</dd> 
<dt><b>--no-prolongation</b></dt> 
<dd>No prolongation of branches in the tree</dd> 
<dt><b>--chi2-threshold|n</b> value</dt> 
<dd>Significance threshold for chi2 (default value 0.01)</dd> 
<dt><b>--permutations|r</b> number</dt> 
<dd>Number of permutations used to calculate exact p_values (Only for association test)</dd> 
<dt><b>--number-of-trees-to-analyse</b> number</dt> 
<dd>Number of trees to analyse in the localisation analysis (only for localisation method using S-character)</dd> 
<dt><b>--tree-to-analyse</b> number</dt> 
<dd>With this option, you can specify the tree to use (instead of random). Can be used several times to specify multiple trees.</dd> 
<dt><b>--s-site-number</b> number</dt> 
<dd>Number of the S character site in the sequence (only for localisation method using S-character)</dd> 
<dt><b>--s-site-characters</b> transition</dt> 
<dd>Character states for the S character: ancestral state -&gt; derived state ex: G-&gt;C or 0-&gt;1 (only for localisation method using S-character)</dd> 
<dt><b>--co-evo|e</b> &quot;simple&quot;|&quot;double&quot;</dt> 
<dd>Type of co-evolution indice <br/> simple: only the anc -&gt; der transition of S is used <br/> double: the two possible transitions are used</dd> 
<dt><b>--print-tree</b></dt> 
<dd>If this option is selected, the tree will be printed to the output</dd> 
<dt><b>--anc-seq</b> anc_seq</dt> 
<dd>With this option, you can specify the ancestral sequence. This option is only useful when the tree is reconstructed using the mix program of phylip with the ancestral states specified in the file &quot;ancestors&quot;</dd> 
<dt><b>--nb-files</b> number</dt> 
<dd>With this option, you specify the number of input files (1 and 2) to analyse This option only works for the association test. Be careful if the number of trees is not the same for the different input files: if the chosen tree doesn't exist in one file, the program wil not work correctly</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>This program</b> performs</p>
<p>(a) an association test between a candidate gene and disease or a quantitative trait</p>
<p>(b) a localsation tests: it detects which SNP is involved in the determinism of the disease or the quantitative trait</p>
<p>These two tests are based on the analysis of haplotype phylogenetic trees.</p>
