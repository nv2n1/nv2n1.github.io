---
title: "cws-11d.x(1)"
name: "cws-11d-x"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cws-11d-x/"
description: "cws.x, cws-<num>d.x – create weight systems and combined weight systems."
---

<p>cws.x, cws-&lt;num&gt;d.x – create weight systems and combined weight systems.</p> <h2>SYNOPSIS</h2>
<pre><code>cws.x -&lt;options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The cws-&lt;num&gt;d.x variant programs, where &lt;num&gt; is one of 4, 5, 6 and 11 work in different dimensions ; cws.x defaults to dimension 6.</p>
<p>Beware: the first option must be -w, -c, -i, -d or -h.</p> <h3>Options</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>print this information</dd> 
<dt><b>-f</b></dt> 
<dd>use as filter; otherwise parameters denote I/O files</dd> 
<dt><b>-w</b># [L H] make IP weight systems for #-dimensional polytopes.</dt> 
<dd>For #&gt;4 the lowest and highest degrees L&lt;=H are required.</dd> 
<dt><b>-r</b>/-t make reflexive/transversal weight systems (optional).</dt> 
 
<dt><b>-c</b>#</dt> 
<dd>make combined weight systems for #-dimensional polytopes. For #&lt;=4 all relevant combinations are made by default, otherwise the following option is required:</dd>
<dd><b>-n[</b>#] followed by the names wf_1 ... wf_# of weight files</dd> 
 
<dd>currently #=2,3 are implemented.</dd> 
 
<dd>[-t] followed by # numbers n_i specifies the CWS-type, i.e.</dd> 
 
<dd>the numbers n_i of weights to be selected from wf_i. Currently all cases with n_i&lt;=2 are implemented.</dd></dl>
<dl> 
<dt><b>-i</b></dt> 
<dd>compute the polytope data M:p v [F:f] N:p [v] for all IP CWS, where p and v denote the numbers of lattice points and vertices of a dual pair of IP polytopes; an entry F:f and no v for N indicates a non-reflexive `dual pair'.</dd> 
<dt><b>-d</b>#</dt> 
<dd>compute basic IP weight systems for #-dimensional reflexive Gorenstein cones;</dd> 
<dt><b>-r</b>#</dt> 
<dd>specifies the index as #/2.</dd> 
<dt><b>-2</b></dt> 
<dd>adjoin a weight of 1/2 to the input weight system.</dd> 
<dt><b>-N</b></dt> 
<dd>make CWS for PPL in N lattice.</dd>
</dl> <h2>SEE ALSO</h2>
<p>A complete manual is available here : http://arxiv.org/abs/1205.4147</p>
