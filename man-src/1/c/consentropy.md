---
title: "consEntropy(1)"
name: "consentropy"
section: "1"
letter: "c"
url: "/docs/linux/man/1-consentropy/"
description: "consEntropy – For use with phastCons. Given phylogenetic models for conserved and"
---

<p>consEntropy – For use with phastCons. Given phylogenetic models for conserved and</p> <h2>DESCRIPTION</h2>
<p>For use with phastCons. Given phylogenetic models for conserved and</p>
<dl> 
 
<dd>non-conserved states, the target coverage, and the (prior) expected length of a conserved element, compute the relative entropy (H) of the phylogenetic models, the expected minimum number of conserved sites required to predict conserved element (L_min), the &quot;phylogenetic information threshold&quot; (PIT = L_min * H), and the expected maximum number of nonconserved sites tolerated within a conserved element (L_max). Also will make a recommendation for a new prior expected length based on a given target value of L_min*H (see <b>--LminH</b>).</dd>
</dl> <h2>SYNOPSIS</h2>
<p>consEntropy [OPTIONS] &lt;target-coverage&gt; &lt;expected-length&gt; \</p><dl> 
 
<dd>[ &lt;cons.mod&gt; &lt;noncons.mod&gt; ]</dd>
</dl><h2>OPTIONS</h2>
<p><b>--H</b>, <b>-H</b> &lt;value&gt;</p>
<dl> 
 
<dd>Instead of computing the relative entropy from two .mod files, just use the specified value. The .mod files aren't required in this case.</dd>
</dl>
<p><b>--LminH</b>, <b>-L</b> &lt;value&gt; [or <b>--NH</b>/-N, for backward compatibility]</p>
<dl> 
 
<dd>Report the expected length that would produce the specified value of L_min * H (i.e., the specified PIT), assuming H remains constant (it generally won't). Can be used iteratively to converge on a desired PIT.</dd>
</dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this help message.</dd>
</dl> <h3>NOTE:</h3>
<dl> 
 
<dd>The relative entropy is currently computed by brute force, i.e., by enumerating all possible labelings of the leaves of the tree. This approach won't be feasible with large trees.</dd>
</dl>
