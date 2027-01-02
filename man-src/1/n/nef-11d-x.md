---
title: "nef-11d.x(1)"
name: "nef-11d-x"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nef-11d-x/"
description: "nef.x, nef-<num>d.x – compute Hodge numbers of nef-partitions"
---

<p>nef.x, nef-&lt;num&gt;d.x – compute Hodge numbers of nef-partitions</p> <h2>SYNOPSIS</h2>
<pre><code>nef.x &lt;Options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The nef-&lt;num&gt;d.x variant programs, where &lt;num&gt; is one of 4, 5, 6 and 11 work in different dimensions ; nef.x defaults to dimension 6.</p> <h3>Options</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>prints this information</dd> 
<dt><b>-f</b> or -</dt> 
<dd>use as filter; otherwise parameters denote I/O files</dd> 
<dt><b>-N</b></dt> 
<dd>input is in N-lattice (default is M)</dd> 
<dt><b>-H</b></dt> 
<dd>gives full list of Hodge numbers</dd> 
<dt><b>-Lv</b></dt> 
<dd>prints L vector of Vertices (in N-lattice)</dd> 
<dt><b>-Lp</b></dt> 
<dd>prints L vector of Points (in N-lattice)</dd> 
<dt><b>-p</b></dt> 
<dd>prints only partitions, no Hodge numbers</dd> 
<dt><b>-D</b></dt> 
<dd>calculates also direct products</dd> 
<dt><b>-P</b></dt> 
<dd>calculates also projections</dd> 
<dt><b>-t</b></dt> 
<dd>full time info</dd> 
<dt><b>-cCODIM</b></dt> 
<dd>codimension (default = 2)</dd> 
<dt><b>-Fcodim</b></dt> 
<dd>fibrations up to codim (default = 2)</dd> 
<dt><b>-y</b></dt> 
<dd>prints poly/CWS in M lattice if it has nef-partitions</dd> 
<dt><b>-S</b></dt> 
<dd>information about #points calculated in S-Poly</dd> 
<dt><b>-T</b></dt> 
<dd>checks Serre-duality</dd> 
<dt><b>-s</b></dt> 
<dd>don't remove symmetric nef-partitions</dd> 
<dt><b>-n</b></dt> 
<dd>prints polytope only if it has nef-partitions</dd> 
<dt><b>-v</b></dt> 
<dd>prints vertices and #points of input polytope in one line; with <b>-u</b>, <b>-l</b> the output is limited by #points:</dd> 
<dt><b>-uPOINTS</b></dt> 
<dd>... upper limit of #points (default = POINT_Nmax)</dd> 
<dt><b>-lPOINTS</b></dt> 
<dd>... lower limit of #points (default = 0)</dd> 
<dt><b>-m</b></dt> 
<dd>starts with [d w1 w2 ... wk d=d_1 d_2 (Minkowski sum)</dd> 
<dt><b>-R</b></dt> 
<dd>prints vertices of input if not reflexive</dd> 
<dt><b>-V</b></dt> 
<dd>prints vertices of N-lattice polytope</dd> 
<dt><b>-Q</b></dt> 
<dd>only direct products (up to lattice Quotient)</dd> 
<dt><b>-gNUMBER</b></dt> 
<dd>prints points of Gorenstein polytope in N-lattice</dd> 
<dt><b>-dNUMBER</b></dt> 
<dd>prints points of Gorenstein polytope in M-lattice</dd> 
<dt>if NUMBER = 0 ... no</dt> 
<dd>0/1 info</dd> 
<dt>if NUMBER = 1 ... no redundant</dt> 
<dd>0/1 info (=default)</dd> 
<dt>if NUMBER = 2 ... full</dt> 
<dd>0/1 info</dd> 
<dt><b>-G</b></dt> 
<dd>Gorenstein cone: input &lt;-&gt; support polytope</dd>
</dl> <h2>SEE ALSO</h2>
<p>A complete manual is available here : http://arxiv.org/abs/1205.4147</p>
