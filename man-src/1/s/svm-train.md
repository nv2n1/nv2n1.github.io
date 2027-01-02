---
title: "svm-train(1)"
name: "svm-train"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svm-train/"
description: "svm-train – train one or more SVM instance(s) on a given data set to produce a model file"
---

<p>svm-train – train one or more SVM instance(s) on a given data set to produce a model file</p> <h2>SYNOPSIS</h2>
<p>svm-train [-s svm_type ] [ -t kernel_type ] [ -d degree ] [ -g gamma ] [ -r coef0 ] [ -c cost ] [ -n nu ] [ -p epsilon ] [ -m cachesize ] [ -e epsilon ] [ -h shrinking ] [ -b probability_estimates ] ] [ -wi weight ] [ -v n ] [ -q ]</p><p>training_set_file [ model_file ]</p><h2>DESCRIPTION</h2>
<p><b>svm-train</b> trains a Support Vector Machine to learn the data indicated in the <i>training_set_file</i> <br/> and produce a <i>model_file</i> <br/> to save the results of the learning optimization. This model can be used later with <b>svm_predict</b>(1) or other LIBSVM enabled software.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-s svm_type</dt> 
<dd>svm_type defaults to 0 and can be any value between 0 and 4 as follows:</dd>
</dl>
<dl> 
<dt><b>0</b></dt> 
<dd>-- <i>C-SVC</i></dd> 
<dt><b>1</b></dt> 
<dd>-- <i>nu-SVC</i></dd> 
<dt><b>2</b></dt> 
<dd>-- <i>one-class SVM</i></dd> 
<dt><b>3</b></dt> 
<dd>-- <i>epsilon-SVR</i></dd> 
<dt><b>4</b></dt> 
<dd>-- <i>nu-SVR</i>  </dd>
</dl>
<dl> 
<dt>-t kernel_type</dt> 
<dd>kernel_type defaults to 2 (Radial Basis Function (RBF) kernel) and can be any value between 0 and 4 as follows:</dd>
</dl>
<dl> 
<dt><b>0</b></dt> 
<dd>-- <i>linear: u.v</i></dd> 
<dt><b>1</b></dt> 
<dd>-- <i>polynomial: (gamma*u.v + coef0)^degree</i></dd> 
<dt><b>2</b></dt> 
<dd>-- <i>radial basis function: exp(-gamma*|u-v|^2)</i></dd> 
<dt><b>3</b></dt> 
<dd>-- <i>sigmoid: tanh(gamma*u.v + coef0)</i></dd> 
<dt><b>4</b></dt> 
<dd>-- <i>precomputed kernel (kernel values in training_set_file)</i> --</dd>
</dl>
<dl> 
<dt>-d degree</dt> 
<dd>Sets the <i>degree</i> of the kernel function, defaulting to 3</dd> 
<dt>-g gamma</dt> 
<dd>Adjusts the <i>gamma</i> in the kernel function (default 1/k)</dd> 
<dt>-r coef0</dt> 
<dd>Sets the <i>coef0</i> (constant offset) in the kernel function (default 0)</dd> 
<dt>-c cost</dt> 
<dd>Sets the parameter C ( <i>cost</i> ) of C-SVC, epsilon-SVR, and nu-SVR (default 1)</dd> 
<dt>-n nu</dt> 
<dd>Sets the parameter <i>nu</i> of nu-SVC, one-class SVM, and nu-SVR (default 0.5)</dd> 
<dt>-p epsilon</dt> 
<dd>Set the <i>epsilon</i> in the loss function of epsilon-SVR (default 0.1)</dd> 
<dt>-m cachesize</dt> 
<dd>Set the cache memory size to <i>cachesize</i> in MB (default 100)</dd> 
<dt>-e epsilon</dt> 
<dd>Set the tolerance of termination criterion to <i>epsilon</i> (default 0.001)</dd> 
<dt>-h shrinking</dt> 
<dd>Whether to use the <i>shrinking</i> <br/> heuristics, 0 or 1 (default 1)</dd> 
<dt>-b probability-estimates</dt> 
<dd><i>probability_estimates</i> is a binary value indicating whether to calculate probability estimates when training the SVC or SVR model. Values are 0 or 1 and defaults to 0 for speed.</dd> 
<dt>-wi weight</dt> 
<dd>Set the parameter C (cost) of class <i>i</i> to weight*C, for C-SVC (default 1)</dd> 
<dt>-v n</dt> 
<dd>Set <i>n</i> for <i>n</i> -fold cross validation mode</dd> 
<dt>-q</dt> 
<dd>quiet mode; suppress messages to stdout.</dd>
</dl> <h2>FILES</h2>
<p><i>training_set_file</i> must be prepared in the following simple sparse training vector format:</p>

<dl> 
<dt>&lt;label&gt; &lt;index1&gt;:&lt;value1&gt; &lt;index2&gt;:&lt;value2&gt; . . .</dt> 
 
<dt> <br/> .</dt> 
 
<dt> <br/> .</dt> 
 
<dt> <br/> .</dt> 
 
<dt>There is one sample per line. Each sample consists of a target value (label or regression target) followed by a sparse representation of the input vector. All unmentioned coordinates are assumed to be 0. For classification, &lt;label&gt; is an integer indicating the class label (multi-class is supported). For regression, &lt;label&gt; is the target value which can be any real number. For one-class SVM, it's not used so can be any number. Except using precomputed kernels (explained in another section), &lt;index&gt;:&lt;value&gt; gives a feature (attribute) value. &lt;index&gt; is an integer starting from 1 and &lt;value&gt; is a real number. Indices must be in an ASCENDING order.</dt> 

</dl> <h2>ENVIRONMENT</h2>
<p>No environment variables.</p>
 <h2>DIAGNOSTICS</h2>
<p>None documented; see Vapnik et al.</p> <h2>BUGS</h2>
<p>Please report bugs to the Debian BTS.</p> <h2>AUTHOR</h2>
<p>Chih-Chung Chang, Chih-Jen Lin &lt;cjlin@csie.ntu.edu.tw&gt;, Chen-Tse Tsai &lt;ctse.tsai@gmail.com&gt; (packaging)</p> <h2>SEE ALSO</h2>
<p><b>svm-predict</b>(1), <b>svm-scale</b>(1)</p>
