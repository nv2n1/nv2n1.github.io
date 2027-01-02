---
title: "tradis_comparison(1)"
name: "tradis_comparison"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tradis_comparison/"
description: "tradis_comparison – bio-tradis: compares two experimental conditions using the method of Dembek et al."
---

<p>tradis_comparison – bio-tradis: compares two experimental conditions using the method of Dembek et al.</p> <h2>SYNOPSIS</h2>
<pre><code>tradis_comparison [-h] [-f] [-t read cutoff] [-o outputfile.csv] [-p outputplot.pdf] --controls controls.txt --conditions conditions.txt</code></pre><h2>DESCRIPTION</h2>
<p>Compares two experimental conditions using the method of Dembek et al. mBio 2015. Read counts per gene are compared using edgeR. This analysis requires experimental replicates.</p> <h2>OPTIONS</h2> <h3>Required Arguments:</h3>
<dl> 
<dt><b>--controls</b></dt> 
<dd>control libraries, generally growth in a permissive condition</dd> 
<dt><b>--conditions</b></dt> 
<dd>libraries exposed to the experimental condition being compared</dd>
</dl> <h3>Optional Arguments:</h3>
<dl> 
<dt><b>-o</b></dt> 
<dd>output filename</dd> 
<dt><b>-p</b></dt> 
<dd>output filename for diagnostic plots</dd> 
<dt><b>-f</b></dt> 
<dd>enable filtering on minimum read counts</dd> 
<dt><b>-t</b></dt> 
<dd>if <b>--filter</b> is enabled, sets minimum read count necessary in one condition for a gene to be included in the comparison.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
