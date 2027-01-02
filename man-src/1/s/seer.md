---
title: "seer(1)"
name: "seer"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seer/"
description: "seer – sequence element enrichment analysis"
---

<p>seer – sequence element enrichment analysis</p> <h2>DESCRIPTION</h2>
<p>Sequence Element Enrichment Analysis</p>
<p>The .pheno file format is tab separated, two columns with sample name, one with phenotype. Phenotypes of only 0 or 1 will be treated as binary, any other value and the phenotype will be treated as quantitative. Therefore for missing phenotype values the sample should simply be excluded from this file.</p> <h2>OPTIONS</h2> <h3>Required options:</h3>
<dl> 
<dt><b>-k</b> [ <b>--kmers</b> ] arg</dt> 
<dd>dsm kmer output file</dd> 
<dt><b>-p</b> [ <b>--pheno</b> ] arg</dt> 
<dd>.pheno metadata</dd>
</dl> <h3>Covariate options:</h3>
<dl> 
<dt><b>--struct</b> arg</dt> 
<dd>mds values from kmds</dd> 
<dt><b>--covar_file</b> arg</dt> 
<dd>file containing covariates</dd> 
<dt><b>--covar_list</b> arg</dt> 
<dd>list of columns covariates to use. Format is 1,2q,3 (use q for quantitative)</dd>
</dl> <h3>Performance options:</h3>
<dl> 
<dt><b>--threads</b> arg (=1)</dt> 
<dd>number of threads. Suggested: 4</dd>
</dl> <h3>Filtering options:</h3>
<dl> 
<dt><b>--no_filtering</b></dt> 
<dd>turn off all filtering and peform tests on all kmers input</dd> 
<dt><b>--max_length</b> arg (=100)</dt> 
<dd>maximum kmer length</dd> 
<dt><b>--maf</b> arg (=0.01)</dt> 
<dd>minimum kmer frequency</dd> 
<dt><b>--min_words</b> arg</dt> 
<dd>minimum kmer occurrences. Overrides <b>--maf</b></dd> 
<dt><b>--chisq</b> arg (=10e-5)</dt> 
<dd>p-value threshold for initial chi squared test. Set to 1 to show all</dd> 
<dt><b>--pval</b> arg (=10e-8)</dt> 
<dd>p-value threshold for final logistic test. Set to 1 to show all</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>--print_samples</b></dt> 
<dd>print lists of samples significant kmers were found in</dd> 
<dt><b>--version</b></dt> 
<dd>prints version and exits</dd> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>full help message</dd>
</dl> <h2>EXAMPLES</h2>
<p>Basic usage:</p>
<dl> 
 
<dd>seer -k dsm_input.txt.gz --pheno metadata.pheno &gt; significant_kmers.txt</dd>
</dl>
<p>To use the kmds output, increase execution speed and give the most complete output</p>
<dl> 
 
<dd>seer -k filtered.gz --pheno metadata.pheno --struct filtered.dsm --threads 4 --print_samples</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
