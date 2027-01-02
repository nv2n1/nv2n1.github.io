---
title: "filter_seer(1)"
name: "filter_seer"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filter_seer/"
description: "filter_seer – post filtering of significant kmers"
---

<p>filter_seer – post filtering of significant kmers</p> <h2>DESCRIPTION</h2>
<p>Post filtering of significant kmers.</p>
<p>This program belongs to seer(1) (Sequence Element (kmer) Enrichment Analysis).</p> <h2>OPTIONS</h2> <h3>Required options:</h3>
<dl> 
<dt><b>-k</b> [ <b>--kmers</b> ] arg</dt> 
<dd>file of output from seer</dd>
</dl> <h3>Filtering options:</h3>
<dl> 
<dt><b>--chisq</b> arg</dt> 
<dd>minimum unadjusted p-value to output</dd> 
<dt><b>--pval</b> arg</dt> 
<dd>minimum adjusted p-value to output</dd> 
<dt><b>--maf</b> arg</dt> 
<dd>minimum maf/max 1-maf to output</dd> 
<dt><b>--beta</b> arg</dt> 
<dd>minimum |beta| to output</dd> 
<dt><b>--substr</b></dt> 
<dd>remove smaller kmers completely represented elsewhere</dd> 
<dt><b>--pos_beta</b></dt> 
<dd>output positive effect sizes only</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>-s</b> [ <b>--sort</b> ] arg</dt> 
<dd>field to sort on: chisq, pval, maf or beta</dd> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>full help message</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
