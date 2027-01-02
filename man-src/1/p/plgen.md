---
title: "plgen(1)"
name: "plgen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plgen/"
description: "plgen – generate samples from a power-law distribution"
---

<p>plgen – generate samples from a power-law distribution</p> <h2>SYNOPSIS</h2>
<pre><code>plgen [OPTIONS] num_samples gamma [kappa]</code></pre><h2>DESCRIPTION</h2>
<p>Generates a given number of samples from a power-law distribution with an optional exponential cutoff. The pdf being sampled is given as follows:</p>
<p>P(k) = C * k^(<b>-gamma</b>) * exp(<b>-k</b>/kappa)</p>
<p>where C is an appropriate normalization constant. gamma is given by the second command line argument, kappa is given by the <b>-k</b> switch.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>shows this help message</dd> 
<dt><b>-v</b></dt> 
<dd>shows version information</dd> 
<dt><b>-c</b></dt> 
<dd>generate continuous samples</dd> 
<dt><b>-k</b> KAPPA</dt> 
<dd>use exponential cutoff with kappa = KAPPA</dd> 
<dt><b>-o</b> OFFSET</dt> 
<dd>add OFFSET to each generated sample</dd> 
<dt><b>-s</b> SEED</dt> 
<dd>use SEED to seed the random number generator</dd> 
<dt><b>-x</b> XMIN</dt> 
<dd>generate a power-law distribution that starts at XMIN</dd>
</dl>
