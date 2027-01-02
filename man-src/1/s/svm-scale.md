---
title: "svm-scale(1)"
name: "svm-scale"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svm-scale/"
description: "svm-scale – scale data to a restricted range as preprocessing for SVM training"
---

<p>svm-scale – scale data to a restricted range as preprocessing for SVM training</p> <h2>SYNOPSIS</h2>
<pre><code>svm-scale [ -l lower ] [ -u upper ] [ -y y_upper ] [ -s save_filename ] [ -r restore_filename ] datafilename</code></pre><h2>DESCRIPTION</h2>
<p><b>svm-scale</b> reads the given <i>datafilename</i> (a training or testing data file as specified in <b>svm_train(1)</b> or <b>svm_predict(1)</b> ) and scales all dimensions to the given ranges.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-l lower</dt> 
<dd><i>lower</i> is the lowest (minimal) value allowed in each dimension. It defaults to -1.</dd> 
<dt>-u upper</dt> 
<dd><i>upper</i> is the highest (maximal) value allowed in each dimension. It defaults to 1.</dd> 
<dt>-y y_lower</dt> 
<dd><i>y_lower</i> is a boolean value (0 or 1) indicating whether or not y-values (targets) should be scaled. It defaults to 0.</dd> 
<dt>-s save_filename</dt> 
<dd><i>save_filename</i> indicates the filename to save the scaled data to.</dd> 
<dt>-r restore_filename</dt> 
<dd><i>restore_filename</i> indicates the filename reserved to hold the original (unscaled) data in case there is a need to restore.</dd>
</dl> <h2>FILES</h2>
<p><i>datafilename</i> must be a training or testing dataset.</p>
 <h2>ENVIRONMENT</h2>
<p>No environment variables.</p>
 <h2>DIAGNOSTICS</h2>
<p>None documented; see Vapnik et al.</p> <h2>BUGS</h2>
<p>Please report bugs to the Debian BTS.</p> <h2>AUTHOR</h2>
<p>Chih-Chung Chang, Chih-Jen Lin &lt;cjlin@csie.ntu.edu.tw&gt;, Chen-Tse Tsai &lt;ctse.tsai@gmail.com&gt; (packaging)</p> <h2>SEE ALSO</h2>
<p><b>svm-train</b>(1), <b>svm-predict</b>(1)</p>
