---
title: "emmax(1)"
name: "emmax"
section: "1"
letter: "e"
url: "/docs/linux/man/1-emmax/"
description: "emmax: – emmax"
---

<p>emmax: – emmax</p> <h2>SYNOPSIS</h2>
<pre><code>emmax [options]</code></pre><h2>DESCRIPTION</h2>
<p>Required parameters</p>
<p><b>-t</b> [tpedf_prefix] : prefix for tped/tfam files</p>
<dl> 
<dt><b>-o</b> [out_prefix]</dt> 
<dd>: output file name prefix</dd>
</dl>
<p>Likely essential parameters</p>
<p><b>-p</b> [phenof] : 3-column phenotype file with FAMID, INDID at the first two colmns, in the same order of .tfam file. Not required only with <b>-K</b> option <b>-k</b> [kinf] : n * n matrix containing kinship values in the individual order consistent to [tpedf].tfam file. [tpedf].kinf will be used if not specified</p>
<p><b>-c</b> [covf] : multi-column covariate file with FAMID, INDID at the first two colmns, in the same order of .tfam fileOptional parameters</p>
<p><b>-i</b> [in_prefix] : input file name prefix including eigenvectors</p>
<dl> 
<dt><b>-d</b> [# digits]</dt> 
<dd>: precision of the output values (default : 5)</dd>
</dl>
<p><b>-s</b> [start index of SNP] : start index of SNP (default : 0)</p>
<p><b>-e</b> [end index of SNP] : end index of SNP (default : #snps)</p>
<p><b>-w</b> : flag for writing eigenvalues/eigenvector files</p>
<p><b>-D</b> [delimiters] : delimter string in quotation marks</p>
<p><b>-P</b> [# heaer cols in tped] : # of column headers in tped file</p>
<p><b>-F</b> [# heaer cols in tfam] : # of column headers in tfam file</p>
<p>Error : Unknown option character ?Usage: emmax [options] Required parameters</p>
<p><b>-t</b> [tpedf_prefix] : prefix for tped/tfam files</p>
<dl> 
<dt><b>-o</b> [out_prefix]</dt> 
<dd>: output file name prefix</dd>
</dl>
<p>Likely essential parameters</p>
<p><b>-p</b> [phenof] : 3-column phenotype file with FAMID, INDID at the first two colmns, in the same order of .tfam file. Not required only with <b>-K</b> option <b>-k</b> [kinf] : n * n matrix containing kinship values in the individual order consistent to [tpedf].tfam file. [tpedf].kinf will be used if not specified</p>
<p><b>-c</b> [covf] : multi-column covariate file with FAMID, INDID at the first two colmns, in the same order of .tfam fileOptional parameters</p>
<p><b>-i</b> [in_prefix] : input file name prefix including eigenvectors</p>
<dl> 
<dt><b>-d</b> [# digits]</dt> 
<dd>: precision of the output values (default : 5)</dd>
</dl>
<p><b>-s</b> [start index of SNP] : start index of SNP (default : 0)</p>
<p><b>-e</b> [end index of SNP] : end index of SNP (default : #snps)</p>
<p><b>-w</b> : flag for writing eigenvalues/eigenvector files</p>
<p><b>-D</b> [delimiters] : delimter string in quotation marks</p>
<p><b>-P</b> [# heaer cols in tped] : # of column headers in tped file</p>
<p><b>-F</b> [# heaer cols in tfam] : # of column headers in tfam file</p>
