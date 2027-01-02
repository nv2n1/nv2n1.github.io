---
title: "codonw(1)"
name: "codonw"
section: "1"
letter: "c"
url: "/docs/linux/man/1-codonw/"
description: "codonw – Correspondence Analysis of Codon Usage"
---

<p>codonw – Correspondence Analysis of Codon Usage</p>
 <h2>SYNOPSIS</h2>
<pre><code>codonw [inputfile] [outputfile] [bulkoutfile] [options]</code></pre><h2>DESCRIPTION</h2>
<p>CodonW is a package for codon usage analysis. It was designed to simplify Multivariate Analysis (MVA) of codon usage. The MVA method employed in CodonW is correspondence analysis (COA) (the most popular MVA method for codon usage analysis). CodonW can generate a COA for codon usage, relative synonymous codon usage or amino acid usage. Additional analyses of codon usage include investigation of optimal codons, codon and dinucleotide bias, and/or base composition.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show help message</dd> 
<dt><b>-nomenu</b></dt> 
<dd>Prevent the menu interface being displayed</dd> 
<dt><b>-nowarn</b></dt> 
<dd>Prevent warnings about sequences being displayed</dd> 
<dt><b>-silent</b></dt> 
<dd>Overwrite files silently</dd> 
<dt><b>-totals</b></dt> 
<dd>Concatenate all genes in inputfile</dd> 
<dt><b>-machine</b></dt> 
<dd>Machine readable output</dd> 
<dt><b>-human</b></dt> 
<dd>Human readable output</dd> 
<dt><b>-code</b> N</dt> 
<dd>Genetic code as defined under menu 3 option 5</dd> 
<dt><b>-f_type</b> N</dt> 
<dd>Fop/CBI codons as defined by menu 3 option 6</dd> 
<dt><b>-c_type</b> N</dt> 
<dd>Cai fitness values as defined by menu 3 option 7</dd> 
<dt><b>-t</b> (char)</dt> 
<dd>Column separator to be used in output files (comma,tab,space)</dd>
</dl>
<p>Codon usage indices and Amino acid indices</p>
<dl> 
<dt><b>-cai</b></dt> 
<dd>calculate Codon Adaptation Index (CAI)</dd> 
<dt><b>-fop</b></dt> 
<dd>calculate Frequency of OPtimal codons index (FOP)</dd> 
<dt><b>-cbi</b></dt> 
<dd>calculate Codon Bias Index (CBI)</dd> 
<dt><b>-enc</b></dt> 
<dd>Effective Number of Codons (ENc)</dd> 
<dt><b>-gc</b></dt> 
<dd>G+C content of gene (all 3 codon positions)</dd> 
<dt><b>-gcs3</b></dt> 
<dd>GC of synonymous codons 3rd positions</dd> 
<dt><b>-sil_base</b></dt> 
<dd>Base composition at synonymous third codon positions</dd> 
<dt><b>-L_sym</b></dt> 
<dd>Number of synonymous codons</dd> 
<dt><b>-L_aa</b></dt> 
<dd>Total number of synonymous and non-synonymous codons</dd> 
<dt><b>-all_indices</b></dt> 
<dd>All the above indices</dd> 
<dt><b>-aro</b></dt> 
<dd>Calculate aromaticity of protein</dd> 
<dt><b>-hyd</b></dt> 
<dd>Calculate hydropathicity of protein</dd> 
<dt><b>-cai_file</b></dt> 
<dd>{file} User input file of CAI values</dd> 
<dt><b>-cbi_file</b></dt> 
<dd>{file} User input file of CBI values</dd> 
<dt><b>-fop_file</b></dt> 
<dd>{file} User input file of Fop values</dd>
</dl>
<p>Correspondence analysis (COA) options</p>
<dl> 
<dt><b>-coa_cu</b></dt> 
<dd>COA of codon usage frequencies</dd> 
<dt><b>-coa_rscu</b></dt> 
<dd>COA of Relative Synonymous Codon Usage</dd> 
<dt><b>-coa_aa</b></dt> 
<dd>COA of amino acid usage frequencies</dd> 
<dt><b>-coa_expert</b></dt> 
<dd>Generate detailed(expert) statistics on COA</dd> 
<dt><b>-coa_axes</b> N</dt> 
<dd>Select number of axis to record</dd> 
<dt><b>-coa_num</b> N</dt> 
<dd>Select number of genes to use to identify optimal codons values can be whole numbers or a percentage (5 or 10%)</dd>
</dl>
<p>Bulk output options | only one can be selected per analysis</p>
<dl> 
<dt><b>-aau</b></dt> 
<dd>Amino Acid Usage (AAU)</dd> 
<dt><b>-raau</b></dt> 
<dd>Relative Amino Acid Usage (RAAU)</dd> 
<dt><b>-cu</b></dt> 
<dd>Codon Usage (CU) (default)</dd> 
<dt><b>-cutab</b></dt> 
<dd>Tabulation of codon usage</dd> 
<dt><b>-cutot</b></dt> 
<dd>Tabulation of dataset's codon usage</dd> 
<dt><b>-rscu</b></dt> 
<dd>Relative Synonymous Codon Usage (RSCU)</dd> 
<dt><b>-fasta</b></dt> 
<dd>fasta format</dd> 
<dt><b>-tidy</b></dt> 
<dd>fasta format</dd> 
<dt><b>-reader</b></dt> 
<dd>Reader format (codons are separated by spaces)</dd> 
<dt><b>-transl</b></dt> 
<dd>Conceptual translation of DNA to amino acid</dd> 
<dt><b>-base</b></dt> 
<dd>Detailed report of codon G+C composition</dd> 
<dt><b>-dinuc</b></dt> 
<dd>Dinucleotide usage of the three codon pos.</dd> 
<dt><b>-noblk</b></dt> 
<dd>No bulk output to be written to file</dd>
</dl>
<p>Some of the codonw subtools can be directly accessed using shortcuts prefixed with 'codonw-'.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Sascha Steinbiss for the Debian distribution and can be used for any other usage of the program.</p> <h2>SEE ALSO</h2>
<p><b>codonw-rscu</b>(1), <b>codonw-cu</b>(1), <b>codonw-aau</b>(1), <b>codonw-fop</b>(1), <b>codonw-raau</b>(1), <b>codonw-tidy</b>(1), <b>codonw-reader</b>(1), <b>codonw-cutab</b>(1), <b>codonw-cutot</b>(1), <b>codonw-transl</b>(1), <b>codonw-bases</b>(1), <b>codonw-base3s</b>(1), <b>codonw-dinuc</b>(1), <b>codonw-cai</b>(1), <b>codonw-gc3s</b>(1), <b>codonw-gc</b>(1), <b>codonw-cbi</b>(1), <b>codonw-enc</b>(1)</p>
