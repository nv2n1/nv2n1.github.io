---
title: "lefse_run.py(1)"
name: "lefse_run-py"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lefse_run-py/"
description: "lefse_run.py – determine features of organisms, clades, taxonomic units, genes"
---

<p>lefse_run.py – determine features of organisms, clades, taxonomic units, genes</p> <h2>DESCRIPTION</h2>
<p>usage: lefse_run.py [-h] [-o str] [-a float] [-w float] [-l float]</p>
<dl> 
<dt>[--nlogs int] [--verbose int] [--wilc int] [-r str]</dt> 
<dd>[--svm_norm int] [-b int] [-e int] [-c int] [-f float] [-s {0,1,2}] [--min_c int] [-t str] [-y {0,1}] INPUT_FILE OUTPUT_FILE</dd>
</dl>
<p>LEfSe 1.1.01</p> <h3>positional arguments:</h3>
<dl> 
<dt>INPUT_FILE</dt> 
<dd>the input file</dd> 
<dt>OUTPUT_FILE</dt> 
<dd>the output file containing the data for the visualization module</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-o</b> str</dt> 
<dd>set the file for exporting the result (only concise textual form)</dd> 
<dt><b>-a</b> float</dt> 
<dd>set the alpha value for the Anova test (default 0.05)</dd> 
<dt><b>-w</b> float</dt> 
<dd>set the alpha value for the Wilcoxon test (default 0.05)</dd> 
<dt><b>-l</b> float</dt> 
<dd>set the threshold on the absolute value of the logarithmic LDA score (default 2.0)</dd> 
<dt><b>--nlogs</b> int</dt> 
<dd>max log ingluence of LDA coeff</dd> 
<dt><b>--verbose</b> int</dt> 
<dd>verbose execution (default 0)</dd> 
<dt><b>--wilc</b> int</dt> 
<dd>whether to perform the Wicoxon step (default 1)</dd> 
<dt><b>-r</b> str</dt> 
<dd>select LDA or SVM for effect size (default LDA)</dd> 
<dt><b>--svm_norm</b> int</dt> 
<dd>whether to normalize the data in [0,1] for SVM feature waiting (default 1 strongly suggested)</dd> 
<dt><b>-b</b> int</dt> 
<dd>set the number of bootstrap iteration for LDA (default 30)</dd> 
<dt><b>-e</b> int</dt> 
<dd>set whether perform the wilcoxon test only among the subclasses with the same name (default 0)</dd> 
<dt><b>-c</b> int</dt> 
<dd>set whether perform the wilcoxon test ing the Curtis's approach [BETA VERSION] (default 0)</dd> 
<dt><b>-f</b> float</dt> 
<dd>set the subsampling fraction value for each bootstrap iteration (default 0.66666)</dd> 
<dt><b>-s</b> {0,1,2}</dt> 
<dd>set the multiple testing correction options. 0 no correction (more strict, default), 1 correction for independent comparisons, 2 correction for dependent comparison</dd> 
<dt><b>--min_c</b> int</dt> 
<dd>minimum number of samples per subclass for performing wilcoxon test (default 10)</dd> 
<dt><b>-t</b> str</dt> 
<dd>set the title of the analysis (default input file without extension)</dd> 
<dt><b>-y</b> {0,1}</dt> 
<dd>(for multiclass tasks) set whether the test is performed in a one-against-one ( 1 - more strict!) or in a one-againstall setting ( 0 - less strict) (default 0)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
