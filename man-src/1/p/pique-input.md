---
title: "pique-input(1)"
name: "pique-input"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pique-input/"
description: "pique-input – software pipeline for performing genome wide association studies"
---

<p>pique-input – software pipeline for performing genome wide association studies</p> <h2>SYNOPSIS</h2>
<pre><code>pique -i in_prefix -o out_prefix [-d] [-v] [-f in_format] [-k kinship] [-p pheno_file] [-c covar_file [-e n_pc]]</code></pre><h2>OPTIONS</h2> <h3>Mandatory parameters:</h3>
<p><b>-i</b> in_prefix: input prefix for the input files</p>
<p><b>-o</b> out_prefix: output prefix for the output files</p> <h3>Optional parameters:</h3>
<p><b>-d</b> debug: saves intermediate files for debugging</p>
<p><b>-v</b> verbose: display all output from plink and smartpca</p>
<p><b>-f</b> in_format: input file format (default = ped)</p>
<dl> 
 
<dd>ped = requires in_prefix.ped &amp; in_prefix.map files tped = requires in_prefix.tped &amp; in_prefix.tfam files vcf = requires .vcf filename</dd>
</dl>
<p><b>-p</b> pheno_file: phenotype file name</p>
<dl> 
 
<dd>Defaults to [in_prefix].pheno</dd>
</dl>
<p><b>-g</b> group[,group...]: genotype sub-groups to be analysed</p>
<p><b>-n</b> number: minimum number of genotypes in sub-group (default = 20)</p>
<p><b>-k</b> kinship: method to calculate kinship matrix</p>
<dl> 
 
<dd>Either 'IBS' (default) or 'BN' methods</dd>
</dl>
<p><b>-c</b> covar_file: generate covariate file [out_prefix].covar</p>
<dl> 
 
<dd>from SNP information in .ped file using smartpca (EIGENSOFT)</dd>
</dl>
<p><b>-e</b> n_pc: number of eigenvectors to keep from smartpca</p>
<p><b>-m</b> MAF: Minor Allele Frequency</p>
<p><b>-x</b> missing: maximum per-SNP missing</p>
<p>Further details and examples are given in the documentation</p> <h2>AUTHOR</h2>
<p>Tony Travis &lt;tony.travis@abdn.ac.uk&gt; and Alex Douglas &lt;a.douglas@abdn.ac.uk&gt;</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
