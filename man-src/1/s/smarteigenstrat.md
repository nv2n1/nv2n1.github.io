---
title: "smarteigenstrat(1)"
name: "smarteigenstrat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smarteigenstrat/"
description: "smarteigenstrat – reduction of population bias for genetic analyses"
---

<p>smarteigenstrat – reduction of population bias for genetic analyses</p> <h2>SYNOPSIS</h2>
<pre><code>smarteigenstrat -i &lt;genotypefile&gt; -a &lt;indivfile&gt; -b &lt;snpfile&gt; -p &lt;pcafile&gt; -o &lt;outputfile&gt; -l &lt;logfile&gt; -k &lt;numpca&gt; -q &lt;qtlmode&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>smarteigenstrat</b> is part of EIGENSOFT.</p>
<p>The EIGENSOFT package combines functionality from the group's population genetics methods (Patterson et al. 2006) and their EIGENSTRAT stratification method (Price et al. 2006). The EIGENSTRAT method uses principal components analysis to explicitly model ancestry differences between cases and controls along continuous axes of variation; the resulting correction is specific to a candidate marker's variation in frequency across ancestral populations, minimizing spurious associations while maximizing power to detect true associations. The EIGENSOFT package has a built-in plotting script and supports multiple file formats and quantitative phenotypes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>genotype file (PED, PACKEDPED, EIGENSTRAT, ANCESTRYMAP or PACKEDANCESTRYMAP format)-o output file (chisq)</dd> 
<dt><b>-l</b></dt> 
<dd>logfile (screen output,including error messages)</dd> 
<dt><b>-q</b></dt> 
<dd>YES for quantitative phenotype or NO otherwise</dd>
</dl>
<p>For quantitative phenotype, sixth column of .ped file or third column of EIGENSTRAT .ind file should be real numbers. For non-quantitative phenotype, sixth column of .ped or third column should be 'Case' or 'Control'</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
