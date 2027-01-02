---
title: "liblinear-train(1)"
name: "liblinear-train"
section: "1"
letter: "l"
url: "/docs/linux/man/1-liblinear-train/"
description: "liblinear-train – train a linear classifier and produce a model"
---

<p>liblinear-train – train a linear classifier and produce a model</p> <h2>SYNOPSIS</h2>
<pre><code>liblinear-train [options] training_set_file [model_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>liblinear-train</b> trains a linear classifier using liblinear and produces a model suitable for use with <b>liblinear-predict</b>(1).</p>
<p><i>training_set_file</i> is the file containing the data used for training. <i>model_file</i> is the file to which the model will be saved. If <i>model_file</i> is not provided, it defaults to <i>training_set_file.model</i>.</p>
<p>To obtain good performances, sometimes one needs to scale the data. This can be done with <b>svm-scale</b>(1).</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-s <i>type</i></b></dt> 
<dd>Set the type of the solver (default <b>1</b>):  </dd>
</dl> <pre>for multi-class classification</pre>  <pre>0 ... L2-regularized logistic regression (primal)

1 ... L2-regularized L2-loss support vector classification (dual)

2 ... L2-regularized L2-loss support vector classification (primal)

3 ... L2-regularized L1-loss support vector classification (dual)

4 ... multi-class support vector classification

5 ... L1-regularized L2-loss support vector classification

6 ... L1-regularized logistic regression

7 ... L2-regularized logistic regression (dual)

</pre> <pre>for regression</pre>  <pre>11 ... L2-regularized L2-loss support vector regression (primal)

12 ... L2-regularized L2-loss support vector regression (dual)

13 ... L2-regularized L1-loss support vector regression (dual)</pre> <dl> 
<dt><b>-c <i>cost</i></b></dt> 
<dd>Set the parameter C (default: <b>1</b>)</dd> 
<dt><b>-p <i>epsilon</i></b></dt> 
<dd>Set the epsilon in loss function of epsilon-SVR (default: <b>0.1</b>)</dd> 
<dt><b>-e <i>epsilon</i></b></dt> 
<dd>Set the tolerance of the termination criterion <p>-s 0 and 2:</p> </dd>
</dl> <pre>|f'(w)|_2 &lt;= <i>epsilon</i>*min(pos,neg)/l*|f'(w0)|_2, where f is
the primal function and pos/neg are the number of positive/negative data
(default: <b>0.01</b>)</pre> <dl> 
 
<dd>-s 11:  </dd>
</dl> <pre>|f'(w)|_2 &lt;= epsilon*|f'(w0)|_2 (default <b>0.0001</b>)</pre> <dl> 
 
<dd>-s 1, 3, 4 and 7:  </dd>
</dl> <pre>Dual maximal violation &lt;= <i>epsilon</i>; similar to libsvm (default: <b>0.1</b>)</pre> <dl> 
 
<dd>-s 5 and 6:  </dd>
</dl> <pre>|f'(w)|_inf &lt;= <i>epsilon</i>*min(pos,neg)/l*|f'(w0)|_inf, where f is the primal
function (default: <b>0.01</b>)</pre> <dl> 
 
<dd> <pre>-s 12 and 13:

    </pre> </dd>
</dl> <pre>|f'(alpha)|_1 &lt;= epsilon |f'(alpha0)|, where f is the dual function (default <b>0.1</b>)</pre> <dl> 
<dt><b>-B <i>bias</i></b></dt> 
<dd> <pre>If <i>bias</i> &gt;= 0, then instance x becomes [x; bias]; if <i>bias</i> &lt; 0, then
no bias term is added (default: <b>-1</b>)</pre> </dd> 
<dt><b>-w<i>i</i> <i>weight</i></b></dt> 
<dd> <pre>Weights adjust the parameter C of different classes (see README for details)</pre> </dd> 
<dt><b>-v <i>n</i></b></dt> 
<dd> <pre><i>n</i>-fold cross validation mode</pre> </dd> 
<dt><b>-C</b></dt> 
<dd> <pre>Find parameters (C for -s 0, 2 and C, p for -s 11)</pre> </dd> 
<dt><b>-q</b></dt> 
<dd> <pre>Quiet mode (no outputs).</pre> </dd>
</dl>
<p>Option -v randomly splits the data into n parts and calculates cross validation accuracy on them.</p>
<p>Option -C conducts cross validation under different parameters and finds the best one. This option is supported only by -s 0, -s 2 (for finding C) and -s 11 (for finding C, p). If the solver is not specified, -s 2 is used.</p> <h2>EXAMPLES</h2>
<p>Train a linear SVM using L2-loss function:</p>
 <pre> liblinear-train data_file</pre> <p>Train a logistic regression model:</p>
 <pre> liblinear-train -s 0 data_file</pre> <p>Do five-fold cross-validation using L2-loss SVM, using a smaller stopping tolerance 0.001 instead of the default 0.1 for more accurate solutions:</p>
 <pre> liblinear-train -v 5 -e 0.001 data_file</pre> <p>Conduct cross validation many times by L2-loss SVM and find the parameter C which achieves the best cross validation accuracy:</p>
 <pre> train -C datafile</pre> <p>For parameter selection by -C, users can specify other solvers (currently -s 0, -s 2 and -s 11 are supported) and different number of CV folds. Further, users can use the -c option to specify the smallest C value of the search range. This option is useful when users want to rerun the parameter selection procedure from a specified C under a different setting, such as a stricter stopping tolerance -e 0.0001 in the above example. Similarly, for -s 11, users can use the -p option to specify the maximal p value of the search range.</p>
 <pre> train -C -s 0 -v 3 -c 0.5 -e 0.0001 datafile</pre> <p>Train four classifiers:</p> <p>positive negative Cp Cn <br/> class 1 class 2,3,4 20 10 <br/> class 2 class 1,3,4 50 10 <br/> class 3 class 1,2,4 20 10 <br/> class 4 class 1,2,3 10 10</p>  <pre> liblinear-train -c 10 -w1 2 -w2 5 -w3 2 four_class_data_file</pre> <p>If there are only two classes, we train ONE model. The C values for the two classes are 10 and 50:</p>
 <pre> liblinear-train -c 10 -w3 1 -w2 5 two_class_data_file</pre> <p>Output probability estimates (for logistic regression only) using <b>liblinear-predict</b>(1):</p>
 <pre> liblinear-predict -b 1 test_file data_file.model output_file</pre> <h2>SEE ALSO</h2>
<p><b>liblinear-predict</b>(1), <b>svm-predict</b>(1), <b>svm-train</b>(1), <b>svm-scale</b>(1)</p> <h2>AUTHORS</h2>
<p>liblinear-train was written by the LIBLINEAR authors at National Taiwan university for the LIBLINEAR Project.</p>
<p>This manual page was written by Christian Kastner &lt;ckk@debian.org&gt; for the Debian project (and may be used by others).</p>
