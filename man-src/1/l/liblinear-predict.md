---
title: "liblinear-predict(1)"
name: "liblinear-predict"
section: "1"
letter: "l"
url: "/docs/linux/man/1-liblinear-predict/"
description: "liblinear-predict – Make predictions based on a trained linear classifier model"
---

<p>liblinear-predict – Make predictions based on a trained linear classifier model</p> <h2>SYNOPSIS</h2>
<pre><code>linear-predict [options] test_file model_file output_file</code></pre><h2>DESCRIPTION</h2>
<p><b>liblinear-predict</b> uses the linear classifier <i>model-file</i> to make predictions for each of the samples in <i>test_file</i> and stores the results in <i>output_file</i>.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-b <i>(0|1)</i></b></dt> 
<dd>Whether to output probability estimates or not (default: <b>0</b>)</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode (no outputs)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Train a linear SVM using L2-loss function with <b>linear-train</b>(1):</p>
 <pre> liblinear-train data_file</pre> <p>Output probability estimates (for logistic regression only):</p>
 <pre> liblinear-predict -b 1 test_file data_file.model output_file</pre> <h2>SEE ALSO</h2>
<p><b>liblinear-train</b>(1), <b>svm-predict</b>(1), <b>svm-train</b>(1), <b>svm-scale</b>(1)</p> <h2>AUTHORS</h2>
<p>liblinear-predict was written by the LIBLINEAR authors at National Taiwan university for the LIBLINEAR Project.</p>
<p>This manual page was written by Christian Kastner &lt;ckk@debian.org&gt;, for the Debian project (and may be used by others).</p>
