---
title: "svmocas(1)"
name: "svmocas"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svmocas/"
description: "svmocas – train a binary linear SVM classifier"
---

<p>svmocas – train a binary linear SVM classifier</p> <h2>SYNOPSIS</h2>
<pre><code>svmocas [options] example_file model_file</code></pre><h2>DESCRIPTION</h2>
<p><b>svmocas</b> is a program that trains a binary linear SVM classifier using the Optimized Cutting Plane Algorithm for Support Vector Machines (OCAS) and produces a model file.</p>
<p><i>example_file</i> is a file with training examples in SVM^light format, and <i>model_file</i> is the file in which to store the learned linear rule <b>f(x)=w'*x+w0</b>. <i>model_file</i> contains <b>d</b> lines, where <b>d</b> is the number of data dimensions. The first n lines are coordinates of <b>w</b> and the last line is <b>w0</b>.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<p><b>General options:</b></p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v <i>(0|1)</i></b></dt> 
<dd>Set the verbosity level (default: <b>1</b>)</dd>
</dl>
<p><b>Learning options:</b></p>
<dl> 
<dt><b>-c <i>float</i><b></b></b></dt> 
<dd>Regularization constant C. (default: <b>1</b>)</dd> 
<dt><b>-C <i>constants_file</i><b></b></b></dt> 
<dd>If specified, each example has a different regularization constant, taken from the text file <i>constants_file</i>. Each line of the text file must contain a single constant (positive double) for the corresponding example. If <b>-C</b> is used, then the <b>-c</b> option is ignored.</dd> 
<dt><b>-b <i>(0|1)</i></b></dt> 
<dd>Value of the L2-bias feature. A value of 0 implies not having bias. (default: <b>0</b>)</dd> 
<dt><b>-n <i>integer</i></b></dt> 
<dd>Use only the first <i>integer</i> examples for training. By default, <i>integer</i> equals the number of examples in <i>example_file</i>.</dd>
</dl>
<p><b>Optimization options:</b></p>
<dl> 
<dt><b>-m <i>(0|1)</i></b></dt> 
<dd>Solver to be used:  </dd>
</dl> <pre>0 ... standard cutting plane (equivalent to BMRM, SVM^perf)

1 ... OCAS (default)</pre> <dl> 
<dt><b>-s <i>integer</i></b></dt> 
<dd>Cache size for cutting planes. (default: <b>2000</b>)</dd> 
<dt><b>-p <i>integer</i></b></dt> 
<dd>Number of threads. (default: <b>1</b>)</dd>
</dl>
<p><b>Stopping conditions:</b></p>
<dl> 
<dt><b>-a <i>float</i></b></dt> 
<dd>Absolute tolerance TolAbs: halt if <b>QP-QD &lt;= TolAbs</b>. (default: <b>0</b>)</dd> 
<dt><b>-r <i>float</i></b></dt> 
<dd>Relative tolerance TolAbs: halt if <b>QP-QD &lt;= abs(QP)*TolRel</b>. (default: <b>0.01</b>)</dd> 
<dt><b>-q <i>float</i></b></dt> 
<dd>Desired objective value QPValue: halt is <b>QP &lt;= QPValue</b>. (default: <b>0</b>)</dd> 
<dt><b>-t <i>float</i></b></dt> 
<dd>Halts if the solver time (loading time is not counted) exceeds the time given in seconds. (default: <b>infinity</b>)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Train the binary SVM classifier from <i>riply_trn.light</i>, with the regularization constant C=10, bias switched on, verbosity switched off, and save model to <i>svmocas.model</i>:</p>
 <pre> svmocas -c 10 -b 1 -v 0 riply_trn.light svmocas.model</pre> <p>Compute the testing error of the classifier stored in <i>svmocas.model</i> with <b>linclassif</b>(1) using testing examples from <i>riply_tst.light</i> and save the predicted labels to <i>riply_tst.pred</i>:</p>
 <pre> linclassif -e -o riply_tst.pred riply_tst.light svmocas.model</pre> <h2>SEE ALSO</h2>
<p><b>msvmocas</b>(1), <b>linclassif</b>(1).</p> <h2>AUTHORS</h2>
<p>svmocas was written by Vojtech Franc &lt;xfrancv@cmp.felk.cvut.cz&gt; and Soeren Sonnenburg &lt;Soeren.Sonnenburg@tu-berlin.de&gt;.</p>
<p>This manual page was written by Christian Kastner &lt;ckk@debian.org&gt; for the Debian project (and may be used by others).</p>
