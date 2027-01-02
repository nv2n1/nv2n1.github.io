---
title: "heri-split(1)"
name: "heri-split"
section: "1"
letter: "h"
url: "/docs/linux/man/1-heri-split/"
description: "heri-split – splits the dataset into training and testing sets"
---

<p>heri-split – splits the dataset into training and testing sets</p> <h2>SYNOPSIS</h2>
<pre><code>heri-split [OPTIONS] dataset1 [dataset2...]</code></pre><h2>DESCRIPTION</h2>
<p><b>heri-split</b> splits the dataset into several training and testing sets as it is required for N-fold cross-validation. Dataset contains one object per line as in svmlight format. By default stratified sampling is used. That is, all folds contain the same number of objects for each label. If option <b>-c</b> is specified, test<i>N</i>.txt and train<i>N</i>.txt files (also in svmlight format) are created, where <i>N</i> is the number of fold. If option <b>-R</b> is specified, test.txt and train.txt files are created for the same purposes. Also testing_fold.txt file is created, where for each object (one per line) its testing fold number is specified if oprion <b>-c</b> is applied. The file testing_fold.txt contain either 1 for testing set and 0 for training set, if option <b>-R</b> is applied.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help information.</dd> 
<dt><b>-c, --folds</b> <i>count</i></dt> 
<dd>Set the number of folds. This is a mandatory option.</dd> 
<dt><b>-d, --output-dir</b> <i>dir</i></dt> 
<dd>Set the output directory. This is a mandatory option.</dd> 
<dt><b>-r,--random</b></dt> 
<dd>Use random sampling instead of stratified one.</dd> 
<dt><b>-R,--ratio</b></dt> 
<dd>Split the input dataset into training and testing one in the specified ratio (in percents).</dd> 
<dt><b>-s, --seed</b> <i>seed</i></dt> 
<dd>Set the seed value for pseudorandom generator.</dd>
</dl> <h2>HOME</h2>
<p>&lt;http://github.com/cheusov/herisvm&gt;</p> <h2>SEE ALSO</h2>
<p><b>heri-eval</b>(1) <b>heri-stat</b>(1)</p>
