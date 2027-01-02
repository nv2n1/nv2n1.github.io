---
title: "vcf-fix-ploidy(1)"
name: "vcf-fix-ploidy"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-fix-ploidy/"
description: "vcf-fix-ploidy – vcf-fix-ploidy"
---

<p>vcf-fix-ploidy – vcf-fix-ploidy</p> <h2>SYNOPSIS</h2>
<pre><code>cat broken.vcf | vcf-fix-ploidy [OPTIONS] &gt; fixed.vcf</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--assumed-sex</b> &lt;sex&gt;</dt> 
<dd>M or F, required if the list is not complete in <b>-s</b></dd> 
<dt><b>-l</b>, <b>--fix-likelihoods</b></dt> 
<dd>Add or remove het likelihoods (not the default behaviour)</dd> 
<dt><b>-p</b>, <b>--ploidy</b> &lt;file&gt;</dt> 
<dd>Ploidy definition. The default is shown below.</dd> 
<dt><b>-s</b>, <b>--samples</b> &lt;file&gt;</dt> 
<dd>List of sample sexes (sample_name [MF]).</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl> <h3>Default ploidy definition:</h3>
<dl> 
 
<dd>ploidy =&gt; {</dd> 
 
<dd>X =&gt; [</dd> 
 
<dd># The pseudoautosomal regions 60,001-2,699,520 and 154,931,044-155,270,560 with the ploidy 2 { from=&gt;1, to=&gt;60_000, M=&gt;1 }, { from=&gt;2_699_521, to=&gt;154_931_043, M=&gt;1 },</dd> 
 
<dd>], Y =&gt; [</dd> 
 
<dd># No chrY in females and one copy in males { from=&gt;1, to=&gt;59_373_566, M=&gt;1, F=&gt;0 },</dd> 
 
<dd>], MT =&gt; [</dd> 
 
<dd># Haploid MT in males and females { from=&gt;1, to =&gt; 16_569, M=&gt;1, F=&gt;1 },</dd> 
 
<dd>],</dd> 
 
<dd>}</dd>
</dl>
