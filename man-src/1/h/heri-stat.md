---
title: "heri-stat(1)"
name: "heri-stat"
section: "1"
letter: "h"
url: "/docs/linux/man/1-heri-stat/"
description: "heri-stat – calculates precision, recall, F1 and some other things"
---

<p>heri-stat – calculates precision, recall, F1 and some other things</p> <h2>SYNOPSIS</h2>
<p>heri-stat [-R] [-mrca] [-u label] [-t threshold] outcomes_file predictions_file</p><p>heri-stat -1 [-R] [-mrca] [-u label] [-t threshold] [files...]</p><p>heri-stat -g mode [-R] [-xy] outcomes_file predictions_file</p><p>heri-stat -1 -g mode [-R] [files...]</p><p>heri-stat [-h]</p><h2>DESCRIPTION</h2>
<p>The first and second types of <b>heri-stat</b> invocation takes classification dataset and predictions on input, and calculate precision, recall and F1. Unless option <b>-1</b> was applied, <b>heri-stat</b> reads correct classes from <i>outcomes_file</i> (one class per line) and predicted classes from <i>predictions_file</i> (one class per line). It is allowed for <i>predictions_file</i> to contain two tokens per line. The first one is a predicted class, the second one is a score, e.g. probability.</p>
<p>The third and forth type of <b>heri-stat</b> invocation takes regression outcomes and predictions on input (one value per line) and calculate mean absolute error (MAE), mean squared error (MSE) and/or mean absolute error (MAE).</p>
<p>If <b>-1</b> was applied, two or three tokens per line are expected on input: correct value (or class for classification), predicted value (or class), and optional score.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help information.</dd> 
<dt><b>-R, --raw</b></dt> 
<dd>Raw tab-separated output.</dd> 
<dt><b>-m, --micro-avg</b></dt> 
<dd>Disable micro averaged P/R/F1 output.</dd> 
<dt><b>-r, --macro-avg</b></dt> 
<dd>Disable macro averaged P/R/F1 output.</dd> 
<dt><b>-c, --per-class</b></dt> 
<dd>Disable output of per-class statistics.</dd> 
<dt><b>-a, --accuracy</b></dt> 
<dd>Disable output of accuracy.</dd> 
<dt><b>-1, --single</b></dt> 
<dd>2 or 3 tokens per line are expected on input.</dd> 
<dt><b>-u, --unclassified</b> <i>label</i></dt> 
<dd>Set the label for &quot;unclassified&quot; object. If specified, micro-averaged P/R/F1 is calculated instead of accuracy. Also, statistics for this class is not calculated.</dd> 
<dt><b>-t, --treshold</b> <i>value</i></dt> 
<dd>Consider classes with score less than the specified <i>value</i> as unclassified.</dd> 
<dt><b>-g, --regression</b> <i>mode</i></dt> 
<dd>Regression outcomes and predictions are expected on input. If <i>mode</i> contains symbol <i>a</i>, MAE is output, <i>s</i> -- MSE, and <i>r</i> -- RMSE is output.</dd>
</dl> <h2>HOME</h2>
<p>&lt;http://github.com/cheusov/herisvm&gt;</p> <h2>SEE ALSO</h2>
<p><b>heri-eval</b>(1) <b>heri-split</b>(1)</p>
