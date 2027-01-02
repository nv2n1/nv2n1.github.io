---
title: "abba-baba(1)"
name: "abba-baba"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abba-baba/"
description: "abba-baba"
---

<p><b>abba-baba</b></p> <h2>SYNOPSIS</h2>
<pre><code>abba-baba –tree 0,1,2,3 –file my.vcf –type PL</code></pre><h2>DESCRIPTION</h2>
<p><b>abba-baba</b> calculates the tree pattern for four indviduals. This tool assumes reference is ancestral and ignores non <b>abba-baba</b> sites. The output is a boolian value: 1 = true , 0 = false for abba and baba. the tree argument should be specified from the most basal taxa to the most derived.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>     Example:
     D   C  B   A 
     \ /  /    /  
      \  /    /   
       \    /    
        \  /     
         /        
        /         
 --tree A,B,C,D
Output : 4 columns :     
     1. seqid            
     2. position         
     3. abba             
     4. baba             
required: t,tree       -- a zero based comma separated list of target individuals corrisponding to VCF columns
required: f,file       -- a properly formatted VCF.                                                           
required: y,type       -- genotype likelihood format ; genotypes: GP,GL or PL;                                
type: genotype
    </pre> </dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>not 0</b></dt> 
<dd>Failure</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vcflib</b>(1)</p>  <h2>LICENSE</h2>
<p>Copyright 2011-2024 (C) Erik Garrison and vcflib contributors. MIT licensed. Copyright 2020-2024 (C) Pjotr Prins.</p> <h2>AUTHORS</h2>
<p>Erik Garrison and vcflib contributors.</p>
