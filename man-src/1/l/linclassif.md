---
title: "linclassif(1)"
name: "linclassif"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linclassif/"
description: "linclassif – predict labels by a linear classification rule"
---

<p>linclassif – predict labels by a linear classification rule</p> <h2>SYNOPSIS</h2>
<pre><code>linclassif [options] example_file model_file</code></pre><h2>DESCRIPTION</h2>
<p><b>linclassif</b> is a program that predicts labels by a linear classification rule.</p>
<p><i>example_file</i> is a file with testing examples in SVM^light format, and <i>model_file</i> is the file which contains either a binary (two-class) rule <b>f(x)=w'*x+w0</b> or a multi-class rule <b>f(x)=W'*x</b>. These are produced <b>svmocas</b>(1) and <b>msvmocas</b>(1), respectively.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v <i>(0|1)</i></b></dt> 
<dd>Set the verbosity level (default: <b>1</b>)</dd> 
<dt><b>-e</b></dt> 
<dd>Print the classification error computed from predicted labels and labels contained in <i>example_file</i>.</dd> 
<dt><b>-o <i>out_file</i></b></dt> 
<dd>Save predictions to the file <i>out_file</i>.</dd> 
<dt><b>-t <i>(0|1)</i></b></dt> 
<dd>Output type:  </dd>
</dl> <pre>0 ... predicted labels (default)

1 ... discriminant values</pre> <h2>EXAMPLES</h2>
<p>Train the multi-class SVM classifier from example file <i>fiply_trn.light</i>, using <b>svmocas</b>(1) with the regularization constant C=10, verbosity switched off, and save model to <i>svmocas.model</i>:</p>
 <pre> svmocas -c 10 -b 1 -v 0 riply_trn.light svmocas.model</pre> <p>Compute the testing error of the classifier stored in <i>svmocas.model</i> using testing examples from <i>riply_tst.light</i> and save the predicted labels to <i>riply_tst.pred</i>:</p>
 <pre> linclassif -e -o riply_tst.pred riply_tst.light svmocas.model</pre> <h2>SEE ALSO</h2>
<p><b>svmocas</b>(1), <b>msvmocas</b>(1).</p> <h2>AUTHORS</h2>
<p>linclassif was written by Vojtech Franc &lt;xfrancv@cmp.felk.cvut.cz&gt; and Soeren Sonnenburg &lt;Soeren.Sonnenburg@tu-berlin.de&gt;.</p>
<p>This manual page was written by Christian Kastner &lt;debian@kvr.at&gt;, for the Debian project (and may be used by others).</p>
