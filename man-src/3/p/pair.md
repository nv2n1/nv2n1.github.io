---
title: "Pair(3)"
name: "pair"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pair/"
description: "Pair – Operations on pairs."
---

<p>Pair – Operations on pairs.</p> <h2>Module</h2>
<p>Module Pair</p> <h2>Documentation</h2>
<p>Module <b>Pair</b> <br/> : <b>sig end</b></p>

<p>Operations on pairs.</p>

<p><b>Since</b> 5.4</p>

 <h3>Pairs</h3>
<p><i>type</i> <b>('a, 'b)</b> <i>t</i> = <b>'a * 'b</b></p>

<p>The type for pairs.</p>

<p><i>val make</i> : <b>'a -&gt; 'b -&gt; 'a * 'b</b></p>

<p><b>make a b</b> is the pair <b>(a, b)</b> .</p>

<p><i>val fst</i> : <b>'a * 'b -&gt; 'a</b></p>

<p><b>fst (a, b)</b> is <b>a</b> .</p>

<p><i>val snd</i> : <b>'a * 'b -&gt; 'b</b></p>

<p><b>snd (a, b)</b> is <b>b</b> .</p>

<p><i>val swap</i> : <b>'a * 'b -&gt; 'b * 'a</b></p>

<p><b>swap (a, b)</b> is <b>(b, a)</b> .</p>

 <h3>Iterators</h3>
<p><i>val fold</i> : <b>('a -&gt; 'b -&gt; 'c) -&gt; 'a * 'b -&gt; 'c</b></p>

<p><b>fold f (a, b)</b> applies <b>f</b> to <b>a</b> and <b>b</b> .</p>

<p><i>val map</i> : <b>('a -&gt; 'c) -&gt; ('b -&gt; 'd) -&gt; 'a * 'b -&gt; 'c * 'd</b></p>

<p><b>map f g (a, b)</b> applies <b>f</b> to <b>a</b> and <b>g</b> to <b>b</b> .</p>

<p><i>val iter</i> : <b>('a -&gt; unit) -&gt; ('b -&gt; unit) -&gt; 'a * 'b -&gt; unit</b></p>

<p><b>iter f g (a, b)</b> first applies <b>f</b> to <b>a</b> , and then <b>g</b> to <b>b</b> .</p>

<p><i>val map_fst</i> : <b>('a -&gt; 'c) -&gt; 'a * 'b -&gt; 'c * 'b</b></p>

<p><b>map_fst f p</b> applies <b>f</b> to <b>p</b> 's first component.</p>

<p><i>val map_snd</i> : <b>('b -&gt; 'c) -&gt; 'a * 'b -&gt; 'a * 'c</b></p>

<p><b>map_snd f p</b> applies <b>f</b> to <b>p</b> 's second component.</p>

 <h3>Predicates and comparisons</h3>
<p><i>val equal</i> : <b>('a -&gt; 'a -&gt; bool) -&gt; ('b -&gt; 'b -&gt; bool) -&gt; 'a * 'b -&gt; 'a * 'b -&gt; bool</b></p>

<p><b>equal eqa eqb (a1, b1) (a2, b2)</b> is <b>true</b> if and only if <b>eqa a1 a2</b> and <b>eqb b1 b2</b> are both <b>true</b> .</p>

<p><i>val compare</i> : <b>('a -&gt; 'a -&gt; int) -&gt; ('b -&gt; 'b -&gt; int) -&gt; 'a * 'b -&gt; 'a * 'b -&gt; int</b></p>

<p><b>compare cmpa cmpb</b> is a total order on pairs using <b>cmpa</b> to compare the first component, and <b>cmpb</b> to compare the second component. It is implemented by a lexicographic order.</p>
