---
title: "altree-convert(1)"
name: "altree-convert"
section: "1"
letter: "a"
url: "/docs/linux/man/1-altree-convert/"
description: "altree-convert – Title..."
---

<p>altree-convert – Title...</p> <h2>SYNOPSIS</h2>
<p>altree-convert [options]</p><pre><code> Options:
    --version             program version
    --short-help|h        brief help message
    --help                help message with options descriptions
    --man                 full documentation
    --first-input-file|i  input file 1
    --second-input-file|j input file 2 (not mandatory)
    --output-file|o       output file
    --case-control-output|c  output containing the nb cases/controls
    --data-type|t         DNA|NUM
    --phylo-prog|p        PAUP|PHYLIP
    --reconstruct-prog|r  PHASE|FAMHAP
    --data-quali|q        Type of data: qualitative or quantitative
    --nbind-threshold|s   Minimum number of individuals ecquired to keep an haplotype</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the program version and exits.</dd> 
<dt><b>--short-help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a help message with options descriptions and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--first-input-file|i</b></dt> 
<dd>Input file 1 (output of the haplotype reconstruction program)</dd> 
<dt><b>--second-input-file|j</b></dt> 
<dd>Input file 2 (second output of famhap or file containig the disease status)</dd> 
<dt><b>--output-file|o</b></dt> 
<dd>Output file</dd> 
<dt><b>--case-control-output|c</b></dt> 
<dd>Output file containing the number of cases and controls carrying each haplotype</dd> 
<dt><b>--data-type|t</b> &quot;DNA&quot;|&quot;SNP&quot;</dt> 
<dd>Type of data: DNA (ATGCU) or SNP (0-1)</dd> 
<dt><b>--phylo-prog|p</b> &quot;phylip&quot;|&quot;paup&quot;</dt> 
<dd>Phylogeny reconstruction program</dd> 
<dt><b>reconstruct-prog|r</b> &quot;famhap|phase&quot;</dt> 
<dd>Haplotype reconstruction program</dd> 
<dt><b>data-quali|q</b> &quot;qualitative|quantitative&quot;</dt> 
<dd>Type of data analyzed</dd> 
<dt><b>nbind-threshold|s</b></dt> 
<dd>Minimal number of individuals carrying an haplotype recquired to keep it for further analysis. If you want to keep all haplotypes, you must affect 0 to this variable</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>This program</b> will read the given input file(s) and generate an input file for the phylogenetic reconstruction software paup or phylip/paml</p>
