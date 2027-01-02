---
title: "altree-add-S(1)"
name: "altree-add-s"
section: "1"
letter: "a"
url: "/docs/linux/man/1-altree-add-s/"
description: "altree-add-S – Title..."
---

<p>altree-add-S – Title...</p> <h2>SYNOPSIS</h2>
<p>altree-add-S [options]</p><pre><code> Options:
    --version             program version
    --short-help|h        brief help message
    --help                help message with options descriptions
    --man                 full documentation
    --first-input-file|i  input file 1
    --second-input-file|j input file 2 data concerning the trait (qualitative or quantitative)
    --output-file|o       output file
    --epsilon|e           epsilon value
    --data-type|t         data type: SNP or DNA
    --proportion|p        proportion of cases in the sample (for qualitative data only)
    --data-qual|q         data type: qualitative or quantitative
    [--outgroup|g]        name of the outgroup
    --low|l               if an haplotype is present equal or less than -l times, the state of S will be set to "?"</code></pre><h2>OPTIONS</h2>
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
<dd>Input file 1 (paup or phylip file)</dd> 
<dt><b>--second-input-file|j</b></dt> 
<dd>Input file 2, contains the number of times a given haplotypes is carried by case and control individuals (qualitative data) or the quantitative values correqsponding to a givent haplotype (quantitative data)</dd> 
<dt><b>--output-file|o</b></dt> 
<dd>Output file</dd> 
<dt><b>--epsilon|e</b></dt> 
<dd>espilon parameter (see formula in the documentation)</dd> 
<dt><b>--data-type|t</b></dt> 
<dd>Type of data: DNA (ATGCU) or SNP (0-1)</dd> 
<dt><b>--proportion|p</b></dt> 
<dd>Proportion of case individuals in the sample</dd> 
<dt><b>--outgroup|g</b></dt> 
<dd>Name of the outgroup (if it is not in the file containing the number of cases and controls per haplotype)</dd> 
<dt><b>--data-qual|q</b></dt> 
<dd>Specify if the data are qualitative or quantitative</dd> 
<dt><b>--low|l</b></dt> 
<dd>if an haplotype is present equal or less than -l times, the state of S will be set to &quot;?&quot;</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>This program</b> adds a new character (called &quot;character S&quot;) to each haplotype in the input file according to the number of cases and controls carrying it.</p>
