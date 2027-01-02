---
title: "compstruct(1)"
name: "compstruct"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compstruct/"
description: "compstruct evaluates the accuracy of RNA secondary structure predictions, at the on a per-base-pair basis."
---

<dl> 
<dt>compstruct - calculate accuracy of RNA secondary structure predictions</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>compstruct [options] trusted_file test_file</code></pre><h2>DESCRIPTION</h2>
<p><i>compstruct</i> evaluates the accuracy of RNA secondary structure predictions, at the on a per-base-pair basis. The <i>trusted_file</i> contains one or more sequences with trusted (known) RNA secondary structure annotation. The <i>test_file</i> contains the same sequences, in the same order, with predicted RNA secondary structure annotation. <i>compstruct</i> reads the structures and compares them, and calculates both the sensitivity (the number of true base pairs that are correctly predicted) and the specificity (positive predictive value, the number of predicted base pairs that are true). Results are reported for each individual sequence, and in summary for all sequences together.</p>

<p>Both files must contain secondary structure annotation in WUSS notation. Only SELEX and Stockholm formats support structure markup at present.</p>

<p>The default definition of a correctly predicted base pair is that a true pair (i,j) must exactly match a predicted pair (i,j).</p>

<p>Mathews, Zuker, Turner and colleagues (see: Mathews et al., JMB 288:911-940, 1999) use a more relaxed definition. Mathews defines &quot;correct&quot; as follows: a true pair (i,j) is correctly predicted if any of the following pairs are predicted: (i,j), (i+1,j), (i-1,j), (i,j+1), or (i,j-1). This rule allows for &quot;slipped helices&quot; off by one base. The <b>-m</b> option activates this rule for both sensitivity and for specificity. For specificity, the rule is reversed: predicted pair (i,j) is considered to be true if the true structure contains one of the five pairs (i,j), (i+1,j), (i-1,j), (i,j+1), or (i,j-1).</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd> 
<dt><b>-m</b></dt> 
<dd>Use the Mathews relaxed accuracy rule (see above), instead of requiring exact prediction of base pairs.   </dd> 
<dt><b>-p</b></dt> 
<dd>Count pseudoknotted base pairs towards the accuracy, in either trusted or predicted structures. By default, pseudoknots are ignored.</dd>
<dd>Normally, only the <i>trusted_file</i> would have pseudoknot annotation, since most RNA secondary structure prediction programs do not predict pseudoknots. Using the <b>-p</b> option allows you to penalize the prediction program for not predicting known pseudoknots. In a case where both the <i>trusted_file</i> and the <i>test_file</i> have pseudoknot annotation, the <b>-p</b> option lets you count pseudoknots in evaluating the prediction accuracy. Beware, however, the case where you use a pseudoknot-capable prediction program to generate the <i>test_file,</i> but the <i>trusted_file</i> does not have pseudoknot annotation; in this case, <b>-p</b> will penalize any predicted pseudoknots when it calculates specificity, even if they're right, because they don't appear in the trusted annotation; this is probably not what you'd want to do.  </dd></dl> <h2>EXPERT OPTIONS</h2>
<dl> 
<dt><b>--informat</b><i> &lt;s&gt;</i></dt> 
<dd>Specify that the two sequence files are in format <i>&lt;s&gt;. In this case, both files must be in the same</i> format. The default is to autodetect the file formats, in which case they could be different (one SELEX, one Stockholm).  </dd> 
<dt><b>--quiet</b></dt> 
<dd>Don't print any verbose header information.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>afetch</b>(1), <b>alistat</b>(1), <b>compalign</b>(1), <b>revcomp</b>(1), <b>seqsplit</b>(1), <b>seqstat</b>(1), <b>sfetch</b>(1), <b>shuffle</b>(1), <b>sindex</b>(1), <b>sreformat</b>(1), <b>stranslate</b>(1), <b>weight</b>(1).</p>
 <h2>AUTHOR</h2>
<p>Biosquid and its documentation are Copyright (C) 1992-2003 HHMI/Washington University School of Medicine Freely distributed under the GNU General Public License (GPL) See COPYING in the source code distribution for more details, or contact me.</p>

<pre>Sean Eddy
HHMI/Department of Genetics
Washington University School of Medicine
4444 Forest Park Blvd., Box 8510
St Louis, MO 63108 USA
Phone: 1-314-362-7666
FAX  : 1-314-362-2157
Email: eddy@genetics.wustl.edu</pre>
