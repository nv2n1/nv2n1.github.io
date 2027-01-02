---
title: "mori-11d.x(1)"
name: "mori-11d-x"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mori-11d-x/"
description: "mori.x, mori-<num>d.x – star triangulations of a polytope P* in N"
---

<p>mori.x, mori-&lt;num&gt;d.x – star triangulations of a polytope P* in N</p> <h2>SYNOPSIS</h2>
<pre><code>mori.x [-&lt;Option-string&gt;] [in-file [out-file]]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Mori cone of the corresponding toric ambient spaces intersection rings of embedded (CY) hypersurfaces <p>The mori-&lt;num&gt;d.x variant programs, where &lt;num&gt; is one of 4, 5, 6 and 11 work in different dimensions ; mori.x defaults to dimension 6.</p> </dd>
</dl> <h3>Options (concatenate any number of them into &lt;Option-string&gt;):</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>print this information</dd> 
<dt><b>-f</b></dt> 
<dd>use as filter</dd> 
<dt><b>-g</b></dt> 
<dd>general output: triangulation and Stanley-Reisner ideal</dd> 
<dt><b>-I</b></dt> 
<dd>incidence information of the facets (ignoring IPs of facets)</dd> 
<dt><b>-m</b></dt> 
<dd>Mori generators of the ambient space</dd> 
<dt><b>-P</b></dt> 
<dd>IP-simplices among points of P* (ignoring IPs of facets)</dd> 
<dt><b>-K</b></dt> 
<dd>points of P* in Kreuzer polynomial form</dd> 
<dt><b>-b</b></dt> 
<dd>arithmetic genera and Euler number</dd> 
<dt><b>-i</b></dt> 
<dd>intersection ring</dd> 
<dt><b>-c</b></dt> 
<dd>Chern classes of the (CY) hypersurface</dd> 
<dt><b>-t</b></dt> 
<dd>triple intersection numbers</dd> 
<dt><b>-d</b></dt> 
<dd>topological information on toric divisors &amp; del Pezzo conditions</dd> 
<dt><b>-a</b></dt> 
<dd>all of the above except h, f, I and K</dd> 
<dt><b>-D</b></dt> 
<dd>lattice polytope points of P* as input (default CWS)</dd> 
<dt><b>-H</b></dt> 
<dd>arbitrary (also non-CY) hypersurface `H = c1*D1 + c2*D2 + ...' input: coefficients `c1 c2 ...'</dd> 
<dt><b>-M</b></dt> 
<dd>manual input of triangulation</dd>
</dl> <h3>Input</h3>
<dl> 
<dt>1) standard: degrees and weights `d1 w11 w12 ... d2 w21 w22 ...'</dt> 
 
<dt>2) alternative (use <b>-D</b>): `d np' or `np d' (d=Dimension, np=#[points]) and (after newline) np*d coordinates</dt> 

</dl> <h3>Output</h3>
<p>as specified by options</p> <h2>SEE ALSO</h2>
<p>A complete manual is available here : http://arxiv.org/abs/1205.4147</p>
