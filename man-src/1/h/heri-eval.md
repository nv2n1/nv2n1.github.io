---
title: "heri-eval(1)"
name: "heri-eval"
section: "1"
letter: "h"
url: "/docs/linux/man/1-heri-eval/"
description: "heri-eval – evaluate classification algorithm"
---

<p>heri-eval – evaluate classification algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>heri-eval [OPTIONS] dataset [-- SVM_TRAIN_OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>heri-eval</b> runs training algorithm on <i>dataset</i> and then evaluate it using testing set, specified by option <i>-e</i>. If option <i>-n</i> was applied, cross-validation is used for evaluation, training and testing on different folds are run in parallel, thus utilizing available CPUs. If <i>-r</i> is used, the dataset is splitted into training and testing datasets randomly with the specified ratio, and then holdout is run.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help information.</dd> 
<dt><b>-f</b></dt> 
<dd>Enable output of per-fold statistics. See <b>-M</b><i>f</i>.</dd> 
<dt><b>-n</b> <i>N</i></dt> 
<dd>Enable T*<i>N</i>-fold cross-validation mode and set the number of folds to <i>N</i>.</dd> 
<dt><b>-r</b> <i>ratio</i></dt> 
<dd>Split the dataset into training and testing parts with the specified ratio of their sizes (in percents).</dd> 
<dt><b>-t</b> <i>T</i></dt> 
<dd>Enable <i>T</i>*N-fold cross-validation mode and set the number of runs to <i>T</i> which 1 by default.</dd> 
<dt><b>-e</b> <i>testing_dataset</i></dt> 
<dd>Enable hold-out mode and set the testing dataset.</dd> 
<dt><b>-T</b> <i>threshold</i></dt> 
<dd>Set the minimum threshold for making a classification decision. If this flag is applied, micro-average precision, recall, and F1 are calculated instead of accuracy.</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Save predictions from testing sets to the specified file. <p>Format: outcome_class prediction_class [score]</p> </dd> 
<dt><b>-O</b> <i>filename</i></dt> 
<dd>Save incorrectly classified objects to the specified file. <p>Format: #object_number: outcome_class prediction_class [score])</p> </dd> 
<dt><b>-m</b> <i>filename</i></dt> 
<dd>Save confusion matrix to the specified file. <p>Format: frequency : outcome_class prediction_class</p> </dd> 
<dt><b>-p</b> <i>opts</i></dt> 
<dd>Pass the specified <i>opts</i> to <b>heri-stat(1)</b>.</dd> 
<dt><b>-s</b> <i>opts</i></dt> 
<dd>Pass the specified <i>opts</i> to <b>heri-split(1)</b>.</dd> 
<dt><b>-M</b> <i>chars</i></dt> 
<dd>Sets the output mode where chars are: t -- output total statistics, f -- output per-fold statistics, c -- output cross-fold statistics. The default is &quot;-M tc&quot;.</dd> 
<dt><b>-S</b> <i>seed</i></dt> 
<dd>Pass the specified <i>seed</i> to <b>heri-split(1)</b>.</dd> 
<dt><b>-K</b></dt> 
<dd>Keep temporary directory after exiting.</dd> 
<dt><b>-D</b></dt> 
<dd>Turn on the debugging mode, implies -K.</dd>
</dl> <h2>EXAMPLES</h2>
<pre> heri-eval -e testing_set.libsvm training_set.libsvm -- -s 0 -t 0
 export SVM_TRAIN_CMD='liblinear-train'
 export SVM_PREDICT_CMD='liblinear-predict'
 heri-eval -p '-mr' -n 5 training_set.libsvm -- -s 4 -q
 heri-eval -p '-mr' -n 5 training_set.libsvm -- -s 4 -q
 export SVM_TRAIN_CMD='scikit_rf-train --estimators=400'
 export SVM_PREDICT_CMD='scikit_rf-predict'
 heri-eval -p '-c' -Mt -t 50 -r 70 dataset.libsvm
</pre> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>SVM_TRAIN_CMD</i></dt> 
<dd>Training utility, e.g., liblinear-train (the default is svm-train).</dd> 
<dt><i>SVM_PREDICT_CMD</i></dt> 
<dd>Predicting utility, e.g., liblinear-predict (the default is svm-predict).</dd> 
<dt><i>SVM_HERI_STAT_CMD</i></dt> 
<dd>Utility for calculating statistics (the default is <b>heri-stat(1)</b>).</dd> 
<dt><i>SVM_HERI_STAT_ADDONS_CMD</i></dt> 
<dd>Utility for calculating additional statistics (the default is <b>heri-stat-addons(1)</b>).</dd> 
<dt><i>SVM_HERI_SPLIT_CMD</i></dt> 
<dd>Utility for splitting the dataset (the default is <b>heri-split(1)</b>).</dd> 
<dt><i>TMPDIR</i></dt> 
<dd>Temporary directory (the default is /tmp).</dd>
</dl> <h2>HOME</h2>
<p>&lt;http://github.com/cheusov/herisvm&gt;</p> <h2>SEE ALSO</h2>
<p><b>heri-split</b>(1) <b>heri-stat</b>(1)</p>
