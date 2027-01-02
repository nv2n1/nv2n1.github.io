---
title: "svm-subset(1)"
name: "svm-subset"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svm-subset/"
description: "svm-subset – a subset selection tool for LIBSVM"
---

<p>svm-subset – a subset selection tool for LIBSVM</p>
 <h2>SYNOPSIS</h2>
<pre><code>svm-subset [ -s method ] dataset number [ output1 ] [ output2 ]</code></pre><h2>DESCRIPTION</h2>
<p>Training large data is time consuming. Sometimes one should work on a smaller subset first. The python script subset.py randomly selects a specified number of samples. For classification data, we provide a stratified selection to ensure the same class distribution in the subset.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-s method</dt> 

</dl>
<dl> 
<dt><b>0</b></dt> 
<dd>-- stratified selection (classification only) (default)</dd> 
<dt><b>1</b></dt> 
<dd>-- random selection</dd>
</dl>
<dl> 
<dt>output1</dt> 
<dd>The subset. If output1 is omitted, the subset will be printed on the screen.</dd> 
<dt>output2</dt> 
<dd>The rest of data.  </dd>
</dl> <h2>FILES</h2>
<p>See <b>svm-train</b>(1) for the format of <i>dataset</i></p>
 <h2>EXAMPLES</h2>
<dl> 
 
<dd>svm-subset heart_scale 100 file1 file2</dd>
</dl>
<p>From heart_scale 100 samples are randomly selected and stored in file1. All remaining instances are stored in file2.</p> <h2>BUGS</h2>
<p>Please report bugs to the Debian BTS.</p> <h2>AUTHOR</h2>
<p>Chih-Chung Chang, Chih-Jen Lin &lt;cjlin@csie.ntu.edu.tw&gt;, Chen-Tse Tsai &lt;ctse.tsai@gmail.com&gt; (packaging)</p> <h2>SEE ALSO</h2>
<p><b>svm-train</b>(1), <b>svm-predict</b>(1)</p>
