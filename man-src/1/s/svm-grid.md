---
title: "svm-grid(1)"
name: "svm-grid"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svm-grid/"
description: "svm-grid – a parameter selection tool for LIBSVM"
---

<p>svm-grid – a parameter selection tool for LIBSVM</p>
 <h2>SYNOPSIS</h2>
<pre><code>svm-grid [-log2c begin,end,step ] [ -log2g begin,end,step ] [ -v fold ] [ -svmtrain pathname ] [ -gnuplot pathname ] [ -out pathname ] [ -png pathname ] [ additional_parameters_for_svm-train ] dataset</code></pre><h2>DESCRIPTION</h2>
<p><b>grid.py</b> is a parameter selection tool for C-SVM classification using the RBF (radial basis function) kernel. It uses cross validation (CV) technique to estimate the accuracy of each parameter combination in the specified range and helps you to decide the best parameters for your problem.</p>
 <h2>FILES</h2>
<p>See <b>svm-train</b>(1) for the format of <i>dataset</i></p> <h2>EXAMPLES</h2>
<p>svm-grid -log2c -5,5,1 -log2g -4,0,1 -v 5 -m 300 heart_scale</p>
 <h2>BUGS</h2>
<p>Please report bugs to the Debian BTS.</p>
 <h2>AUTHOR</h2>
<p>Chih-Chung Chang, Chih-Jen Lin &lt;cjlin@csie.ntu.edu.tw&gt;, Chen-Tse Tsai &lt;ctse.tsai@gmail.com&gt; (packaging)</p> <h2>SEE ALSO</h2>
<p><b>svm-train</b>(1), <b>svm-predict</b>(1)</p>
