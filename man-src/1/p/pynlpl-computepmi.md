---
title: "pynlpl-computepmi(1)"
name: "pynlpl-computepmi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pynlpl-computepmi/"
description: "computepmi – manual page for pynlpl-computepmi 0.7.7"
---

<p>computepmi – manual page for pynlpl-computepmi 0.7.7</p> <h2>DESCRIPTION</h2>
<p>usage: pynlpl-computepmi [-h] <b>-f</b> INPUTTEXT [-s] [-t THRESHOLD] [-a] [-A]</p>
<dl> 
 
<dd>[--pmi] [--npmi] [--jaccard] [--dice]</dd>
</dl>
<p>Simple cooccurence computation</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-f</b> INPUTTEXT, <b>--inputtext</b> INPUTTEXT</dt> 
<dd>Input file (plaintext, tokenised, utf-8, one sentence per line) (default: )</dd> 
<dt><b>-s</b>, <b>--sorted</b></dt> 
<dd>Output sorted by co-occurrence score (default: False)</dd> 
<dt><b>-t</b> THRESHOLD, <b>--threshold</b> THRESHOLD</dt> 
<dd>Joined occurrence threshold, do not consider words occurring less than this (default: 1)</dd> 
<dt><b>-a</b>, <b>--adjacency</b></dt> 
<dd>Compute the adjacency fraction (how many co-occurrence are immediate bigrams) (default: False)</dd> 
<dt><b>-A</b>, <b>--discountadjacency</b></dt> 
<dd>Do not take immediately adjacent fragments (bigrams) into account when computing mutual information (requires <b>-a</b>) (default: False)</dd> 
<dt><b>--pmi</b></dt> 
<dd>Compute pointwise mutual information (default: False)</dd> 
<dt><b>--npmi</b></dt> 
<dd>Compute normalised pointwise mutual information (default: False)</dd> 
<dt><b>--jaccard</b></dt> 
<dd>Compute jaccard similarity coefficient (default: False)</dd> 
<dt><b>--dice</b></dt> 
<dd>Compute dice coefficient (default: False)</dd>
</dl>
