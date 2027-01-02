---
title: "poly-11d.x(1)"
name: "poly-11d-x"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poly-11d-x/"
description: "poly.x, poly-<num>d.x – computes data of a polytope"
---

<p>poly.x, poly-&lt;num&gt;d.x – computes data of a polytope</p> <h2>SYNOPSIS</h2>
<pre><code>poly.x [-&lt;Option-string&gt;] [in-file [out-file]]</code></pre><h2>DESCRIPTION</h2>
<p>Computes data of a polytope P</p>
<p>The poly-&lt;num&gt;d.x variant programs, where &lt;num&gt; is one of 4, 5, 6 and 11 work in different dimensions ; poly.x defaults to dimension 6.</p> <h3>Options (concatenate any number of them into &lt;Option-string&gt;):</h3>
<p>h print this information</p>
<p>f use as filter</p>
<p>g general output ; for P reflexive: numbers of (dual) points/vertices, Hodge numbers and if P is not reflexive: numbers of points, vertices, equations</p>
<p>p points of P</p>
<p>v vertices of P</p>
<p>e equations of P/vertices of P-dual</p>
<p>m pairing matrix between vertices and equations</p>
<p>d points of P-dual (only if P reflexive)</p>
<p>a all of the above except h,f</p>
<p>l LG-`Hodge numbers' from single weight input</p>
<p>r ignore non-reflexive input</p>
<p>D dual polytope as input (ref only)</p>
<p>n do not complete polytope or calculate Hodge numbers</p>
<p>i incidence information</p>
<p>s check for span property (only if P from CWS)</p>
<p>I check for IP property</p>
<p>S number of symmetries</p>
<p>T upper triangular form</p>
<p>N normal form</p>
<p>t traced normal form computation</p>
<p>V IP simplices among vertices of P*</p>
<p>P IP simplices among points of P* (with 1&lt;=codim&lt;=# when # is set)</p>
<p>Z lattice quotients for IP simplices</p>
<p># #=1,2,3 fibers spanned by IP simplices with codim&lt;=#</p>
<p>## ##=11,22,33,(12,23): all (fibered) fibers with specified codim(s) when combined: ### = (##)#</p>
<p>A affine normal form</p>
<p>B Barycenter and lattice volume [# ... points at deg #]</p>
<p>F print all facets</p>
<p>G Gorenstein: divisible by I&gt;1</p>
<p>L like 'l' with Hodge data for twisted sectors</p>
<p>U simplicial facets in N-lattice</p>
<p>U1 Fano (simplicial and unimodular facets in N-lattice)</p>
<p>U5 5d fano from reflexive 4d projections (M lattice)</p>
<p>C1 conifold CY (unimodular or square 2-faces)</p>
<p>C2 conifold FANO (divisible by 2 &amp; basic 2 faces)</p>
<p>E symmetries related to Einstein-Kaehler Metrics</p> <h3>Input</h3>
<p>degrees and weights `d1 w11 w12 ... d2 w21 w22 ...' or `d np' or `np d' (d=Dimension, np=#[points]) and (after newline) np*d coordinates</p> <h3>Output</h3>
<p>as specified by options</p> <h2>SEE ALSO</h2>
<p>A complete manual is available here : http://arxiv.org/abs/1205.4147</p>
