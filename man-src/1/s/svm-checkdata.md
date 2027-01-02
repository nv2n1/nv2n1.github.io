---
title: "svm-checkdata(1)"
name: "svm-checkdata"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svm-checkdata/"
description: "svm-checkdata – a LIBSVM format checking tool"
---

<p>svm-checkdata – a LIBSVM format checking tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>svm-checkdata dataset</code></pre><h2>DESCRIPTION</h2>
<p><b>svm-train</b>(1) conducts only a simple check of the input data. To do a detailed check, we provide this python script.</p>
 <h2>FILES</h2>
<p>See <b>svm-train</b>(1) for the format of <i>dataset</i></p>
 <h2>EXAMPLES</h2>
<dl> 
 
<dd>&gt; cat bad_data</dd> 
 
<dd>1 3:1 2:4</dd> 
 
<dd>&gt; svm-checkdata bad_data</dd>
</dl>
<p>line 1: feature indices must be in an ascending order, previous/current features 3:1 2:4 Found 1 lines with error.</p> <h2>BUGS</h2>
<p>Please report bugs to the Debian BTS.</p> <h2>AUTHOR</h2>
<p>Chih-Chung Chang, Chih-Jen Lin &lt;cjlin@csie.ntu.edu.tw&gt;, Chen-Tse Tsai &lt;ctse.tsai@gmail.com&gt; (packaging)</p> <h2>SEE ALSO</h2>
<p><b>svm-train</b>(1), <b>svm-predict</b>(1)</p>
