---
title: "PDL::LinPred(3)"
name: "pdl-linpred"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-linpred/"
description: "PDL::Filter::LinPred – Linear predictive filtering"
---

<p>PDL::Filter::LinPred – Linear predictive filtering</p> <h2>SYNOPSIS</h2>
<pre><code>        $x = PDL::Filter::LinPred-&gt;new(
                {NLags =&gt; 10,
                 LagInterval =&gt; 2,
                 LagsBehind =&gt; 2,
                 Data =&gt; $dat});
        ($pd,$corrslic) = $x-&gt;predict($dat);</code></pre><h2>DESCRIPTION</h2>
<p>A filter by doing linear prediction: tries to predict the next value in a data stream as accurately as possible. The filtered data is the predicted value. The parameters are</p>
<dl> 
<dt>NLags</dt> 
<dd>Number of time lags used for prediction</dd> 
<dt>LagInterval</dt> 
<dd>How many points each lag should be</dd> 
<dt>LagsBehind</dt> 
<dd>If, for some strange reason, you wish to predict not the next but the one after that (i.e. usually f(t) is predicted from f(t-1) and f(t-2) etc., but with LagsBehind =&gt; 2, f(t) is predicted from f(t-2) and f(t-3)).</dd> 
<dt>Data</dt> 
<dd>The input data, which may contain other dimensions past the first (time). The extraneous dimensions are assumed to represent epochs so the data is just concatenated.</dd> 
<dt>AutoCovar</dt> 
<dd>As an alternative to <b>Data</b>, you can just give the temporal autocorrelation function.</dd> 
<dt>Smooth</dt> 
<dd>Don't do prediction or filtering but smoothing.</dd>
</dl>
<p>The method <b>predict</b> gives a prediction for some data plus a corresponding slice of the data, if evaluated in list context. This slice is given so that you may, if you wish, easily plot them atop each other.</p>
<p>The rest of the documentation is under lazy evaluation.</p> <h2>AUTHOR</h2>
<p>Copyright (C) Tuomas J. Lukka 1997. All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
