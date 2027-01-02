---
title: "hmmstat(1)"
name: "hmmstat"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmstat/"
description: "hmmstat – summary statistics for a profile file"
---

<p>hmmstat – summary statistics for a profile file</p>

 <h2>SYNOPSIS</h2>
<pre><code>hmmstat [options] hmmfile</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hmmstat</b> utility prints out a tabular file of summary statistics for each profile in <i>hmmfile</i>.</p>

<p><i>hmmfile</i> may be '-' (a dash character), in which case profiles are read from a stdin pipe instead of from a file.</p>

<p>The columns are:</p>

<dl> 
<dt><b>idx</b></dt> 
<dd>The index of this profile, numbering each profile in the file starting from 1.  </dd> 
<dt><b>name</b></dt> 
<dd>The name of the profile.  </dd> 
<dt><b>accession</b></dt> 
<dd>The optional accession of the profile, or &quot;-&quot; if there is none.  </dd> 
<dt><b>nseq</b></dt> 
<dd>The number of sequences that the profile was estimated from.  </dd> 
<dt><b>eff_nseq</b></dt> 
<dd>The effective number of sequences that the profile was estimated from, after HMMER applied an effective sequence number calculation such as the default entropy weighting.  </dd> 
<dt><b>M</b></dt> 
<dd>The length of the model in consensus residues (match states).  </dd> 
<dt><b>relent</b></dt> 
<dd>Mean relative entropy per match state, in bits. This is the expected (mean) score per consensus position. This is what the default entropy-weighting method for effective sequence number estimation focuses on, so for default HMMER3 models, you expect this value to reflect the default target for entropy-weighting.  </dd> 
<dt><b>info</b></dt> 
<dd>Mean information content per match state, in bits. Probably not useful. Information content is a slightly different calculation than relative entropy.  </dd> 
<dt><b>p relE</b></dt> 
<dd>Mean positional relative entropy, in bits. This is a fancier version of the per-match-state relative entropy, taking into account the transition (insertion/deletion) probabilities; it may be a more accurate estimation of the average score contributed per model consensus position.  </dd> 
<dt><b>compKL</b></dt> 
<dd>Kullback-Leibler divergence from the default background frequency distribution to the average composition of the profile's consensus match states, in bits. The higher this number, the more biased the residue composition of the profile is. Highly biased profiles can slow the HMMER3 acceleration pipeline, by causing too many nonhomologous sequences to pass the filters.   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
