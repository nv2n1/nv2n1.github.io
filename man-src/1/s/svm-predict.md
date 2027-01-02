---
title: "svm-predict(1)"
name: "svm-predict"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svm-predict/"
description: "svm-predict – make predictions based on a trained SVM model file and test data"
---

<p>svm-predict – make predictions based on a trained SVM model file and test data</p> <h2>SYNOPSIS</h2>
<pre><code>svm-predict [ -b probability_estimates ] [ -q ] test_data model_file [ output_file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>svm-predict</b> uses a Support Vector Machine specified by a given input <i>model_file</i> to make predictions for each of the samples in <i>test_data</i> <br/> The format of this file is identical to the training_data file used in <b>svm_train(1)</b> and is just a sparse vector as follows:</p>
<dl> 
<dt>&lt;label&gt; &lt;index1&gt;:&lt;value1&gt; &lt;index2&gt;:&lt;value2&gt; . . .</dt> 
 
<dt> <br/> .</dt> 
 
<dt> <br/> .</dt> 
 
<dt> <br/> .</dt> 
 
<dt>There is one sample per line. Each sample consists of a target value (label or regression target) followed by a sparse representation of the input vector. All unmentioned coordinates are assumed to be 0. For classification, &lt;label&gt; is an integer indicating the class label (multi-class is supported). For regression, &lt;label&gt; is the target value which can be any real number. For one-class SVM, it's not used so can be any number. Except using precomputed kernels (explained in another section), &lt;index&gt;:&lt;value&gt; gives a feature (attribute) value. &lt;index&gt; is an integer starting from 1 and &lt;value&gt; is a real number. Indices must be in an ASCENDING order. If you have label data available for testing then you can enter these values in the test_data file. If they are not available you can just enter 0 and will not know real accuracy for the SVM directly, however you can still get the results of its prediction for the data point.</dt> 
<dd> <p>If <i>output_file</i> is given, it will be used to specify the filename to store the predicted results, one per line, in the same order as the <i>test_data</i> file.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-b probability-estimates</dt> 
<dd><i>probability_estimates</i> is a binary value indicating whether to calculate probability estimates when training the SVC or SVR model. Values are 0 or 1 and defaults to 0 for speed.</dd> 
<dt>-q</dt> 
<dd>quiet mode; suppress messages to stdout.</dd>
</dl> <h2>FILES</h2>
<p><i>training_set_file</i> must be prepared in the following simple sparse training vector format:</p>

<dl> 
<dt>&lt;label&gt; &lt;index1&gt;:&lt;value1&gt; &lt;index2&gt;:&lt;value2&gt; . . .</dt> 
 
<dt> <br/> .</dt> 
 
<dt> <br/> .</dt> 
 
<dt> <br/> .</dt> 
 
<dt>There is one sample per line. Each sample consist of a target value (label or regression target) followed by a sparse representation of the input vector. All unmentioned coordinates are assumed to be 0. For classification, &lt;label&gt; is an integer indicating the class label (multi-class is supported). For regression, &lt;label&gt; is the target value which can be any real number. For one-class SVM, it's not used so can be any number. Except using precomputed kernels (explained in another section), &lt;index&gt;:&lt;value&gt; gives a feature (attribute) value. &lt;index&gt; is an integer starting from 1 and &lt;value&gt; is a real number. Indices must be in an ASCENDING order.</dt> 

</dl> <h2>ENVIRONMENT</h2>
<p>No environment variables.</p>
 <h2>DIAGNOSTICS</h2>
<p>None documented; see Vapnik et al.</p> <h2>BUGS</h2>
<p>Please report bugs to the Debian BTS.</p> <h2>AUTHOR</h2>
<p>Chih-Chung Chang, Chih-Jen Lin &lt;cjlin@csie.ntu.edu.tw&gt;, Chen-Tse Tsai &lt;ctse.tsai@gmail.com&gt; (packaging)</p> <h2>SEE ALSO</h2>
<p><b>svm-train</b>(1), <b>svm-scale</b>(1)</p>
