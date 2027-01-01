---
title: "Stdlib.Bool(3)"
name: "stdlib-bool"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-bool/"
description: "Stdlib.Bool – no description"
---

<p>Stdlib.Bool – no description</p> <h2>Module</h2>
<p>Module Stdlib.Bool</p> <h2>Documentation</h2>
<p>Module <b>Bool</b> <br/> : <b>(module Stdlib__Bool)</b></p>

 <h3>Booleans</h3>
<p><i>type t</i> = <b>bool</b> = <br/> | false <br/> | true</p>

<p>The type of booleans (truth values).</p>
<p>The constructors <b>false</b> and <b>true</b> are included here so that they have paths, but they are not intended to be used in user-defined data types.</p>

<p><i>val not</i> : <b>bool -&gt; bool</b></p>

<p><b>not b</b> is the boolean negation of <b>b</b> .</p>

<p><i>val (&amp;&amp;)</i> : <b>bool -&gt; bool -&gt; bool</b></p>

<p><b>e0 &amp;&amp; e1</b> is the lazy boolean conjunction of expressions <b>e0</b> and <b>e1</b> . If <b>e0</b> evaluates to <b>false</b> , <b>e1</b> is not evaluated. Right-associative operator at precedence level 3/11.</p>

<p><i>val (||)</i> : <b>bool -&gt; bool -&gt; bool</b></p>

<p><b>e0 || e1</b> is the lazy boolean disjunction of expressions <b>e0</b> and <b>e1</b> . If <b>e0</b> evaluates to <b>true</b> , <b>e1</b> is not evaluated. Right-associative operator at precedence level 2/11.</p>

<p><i>val logand</i> : <b>bool -&gt; bool -&gt; bool</b></p>

<p><b>logand b1 b2</b> is <b>true</b> if and only if <b>b1</b> and <b>b2</b> are both <b>true</b> .</p>

<p><i>val logor</i> : <b>bool -&gt; bool -&gt; bool</b></p>

<p><b>logor b1 b2</b> is <b>true</b> if and only if either <b>b1</b> or <b>b2</b> is <b>true</b> .</p>

<p><i>val logxor</i> : <b>bool -&gt; bool -&gt; bool</b></p>

<p><b>logxor b1 b2</b> is <b>true</b> if exactly one of <b>b1</b> and <b>b2</b> is <b>true</b> .</p>

 <h3>Predicates and comparisons</h3>
<p><i>val equal</i> : <b>bool -&gt; bool -&gt; bool</b></p>

<p><b>equal b0 b1</b> is <b>true</b> if and only if <b>b0</b> and <b>b1</b> are both <b>true</b> or both <b>false</b> .</p>

<p><i>val compare</i> : <b>bool -&gt; bool -&gt; int</b></p>

<p><b>compare b0 b1</b> is a total order on boolean values. <b>false</b> is smaller than <b>true</b> .</p>

 <h3>Converting</h3>
<p><i>val to_int</i> : <b>bool -&gt; int</b></p>

<p><b>to_int b</b> is <b>0</b> if <b>b</b> is <b>false</b> and <b>1</b> if <b>b</b> is <b>true</b> .</p>

<p><i>val to_float</i> : <b>bool -&gt; float</b></p>

<p><b>to_float b</b> is <b>0.</b> if <b>b</b> is <b>false</b> and <b>1.</b> if <b>b</b> is <b>true</b> .</p>

<p><i>val to_string</i> : <b>bool -&gt; string</b></p>

<p><b>to_string b</b> is <b>&quot;true&quot;</b> if <b>b</b> is <b>true</b> and <b>&quot;false&quot;</b> if <b>b</b> is <b>false</b> .</p>

<p><i>val seeded_hash</i> : <b>int -&gt; bool -&gt; int</b></p>
<p>A seeded hash function for booleans, with the same output value as <b>Hashtbl.seeded_hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 5.1</p>

<p><i>val hash</i> : <b>bool -&gt; int</b></p>
<p>An unseeded hash function for booleans, with the same output value as <b>Hashtbl.hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.Make</b> .</p>

<p><b>Since</b> 5.1</p>
