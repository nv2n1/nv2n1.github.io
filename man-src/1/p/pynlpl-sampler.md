---
title: "pynlpl-sampler(1)"
name: "pynlpl-sampler"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pynlpl-sampler/"
description: "sampler – manual page for pynlpl-sampler 0.7.7"
---

<p>sampler – manual page for pynlpl-sampler 0.7.7</p> <h2>DESCRIPTION</h2>
<p>usage: pynlpl-sampler [-h] [-t TESTSETSIZE] [-d DEVSETSITE] [-T TRAINSETSITE]</p>
<dl> 
<dt>[-S SEED]</dt> 
<dd>files [files ...]</dd>
</dl>
<p>Extracts random samples from datasets, supports multiple parallel datasets (such as parallel corpora), provided that corresponding data is on the same line.</p> <h3>positional arguments:</h3>
<dl> 
<dt>files</dt> 
<dd>The data sets to sample from, must be of equal size (i.e., same number of lines)</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-t</b> TESTSETSIZE, <b>--testsetsize</b> TESTSETSIZE</dt> 
<dd>Test set size (lines) (default: 0)</dd> 
<dt><b>-d</b> DEVSETSITE, <b>--devsetsite</b> DEVSETSITE</dt> 
<dd>Development set size (lines) (default: 0)</dd> 
<dt><b>-T</b> TRAINSETSITE, <b>--trainsetsite</b> TRAINSETSITE</dt> 
<dd>Training set size (lines), leave unassigned (0) to automatically use all of the remaining data (default: 0)</dd> 
<dt><b>-S</b> SEED, <b>--seed</b> SEED</dt> 
<dd>Seed for random number generator (default: 0)</dd>
</dl>
