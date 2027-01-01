---
title: "Stdlib.Option(3)"
name: "stdlib-option"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-option/"
description: "Stdlib.Option – no description"
---

<p>Stdlib.Option – no description</p> <h2>Module</h2>
<p>Module Stdlib.Option</p> <h2>Documentation</h2>
<p>Module <b>Option</b> <br/> : <b>(module Stdlib__Option)</b></p>

 <h3>Options</h3>
<p><i>type</i> <b>'a</b> <i>t</i> = <b>'a option</b> = <br/> | None <br/> | Some <b>of</b> <b>'a</b></p>

<p>The type for option values. Either <b>None</b> or a value <b>Some v</b> .</p>

<p><i>val none</i> : <b>'a option</b></p>

<p><b>none</b> is <b>None</b> .</p>

<p><i>val some</i> : <b>'a -&gt; 'a option</b></p>

<p><b>some v</b> is <b>Some v</b> .</p>

<p><i>val value</i> : <b>'a option -&gt; default:'a -&gt; 'a</b></p>

<p><b>value o ~default</b> is <b>v</b> if <b>o</b> is <b>Some v</b> and <b>default</b> otherwise.</p>

<p><i>val get</i> : <b>'a option -&gt; 'a</b></p>

<p><b>get o</b> is <b>v</b> if <b>o</b> is <b>Some v</b> and raise otherwise.</p>

<p><b>Raises Invalid_argument</b> if <b>o</b> is <b>None</b> .</p>

<p><i>val bind</i> : <b>'a option -&gt; ('a -&gt; 'b option) -&gt; 'b option</b></p>

<p><b>bind o f</b> is <b>f v</b> if <b>o</b> is <b>Some v</b> and <b>None</b> if <b>o</b> is <b>None</b> .</p>

<p><i>val join</i> : <b>'a option option -&gt; 'a option</b></p>

<p><b>join oo</b> is <b>Some v</b> if <b>oo</b> is <b>Some (Some v)</b> and <b>None</b> otherwise.</p>

<p><i>val map</i> : <b>('a -&gt; 'b) -&gt; 'a option -&gt; 'b option</b></p>

<p><b>map f o</b> is <b>None</b> if <b>o</b> is <b>None</b> and <b>Some (f v)</b> if <b>o</b> is <b>Some v</b> .</p>

<p><i>val fold</i> : <b>none:'a -&gt; some:('b -&gt; 'a) -&gt; 'b option -&gt; 'a</b></p>

<p><b>fold ~none ~some o</b> is <b>none</b> if <b>o</b> is <b>None</b> and <b>some v</b> if <b>o</b> is <b>Some v</b> .</p>

<p><i>val iter</i> : <b>('a -&gt; unit) -&gt; 'a option -&gt; unit</b></p>

<p><b>iter f o</b> is <b>f v</b> if <b>o</b> is <b>Some v</b> and <b>()</b> otherwise.</p>

 <h3>Predicates and comparisons</h3>
<p><i>val is_none</i> : <b>'a option -&gt; bool</b></p>

<p><b>is_none o</b> is <b>true</b> if and only if <b>o</b> is <b>None</b> .</p>

<p><i>val is_some</i> : <b>'a option -&gt; bool</b></p>

<p><b>is_some o</b> is <b>true</b> if and only if <b>o</b> is <b>Some o</b> .</p>

<p><i>val equal</i> : <b>('a -&gt; 'a -&gt; bool) -&gt; 'a option -&gt; 'a option -&gt; bool</b></p>

<p><b>equal eq o0 o1</b> is <b>true</b> if and only if <b>o0</b> and <b>o1</b> are both <b>None</b> or if they are <b>Some v0</b> and <b>Some v1</b> and <b>eq v0 v1</b> is <b>true</b> .</p>

<p><i>val compare</i> : <b>('a -&gt; 'a -&gt; int) -&gt; 'a option -&gt; 'a option -&gt; int</b></p>

<p><b>compare cmp o0 o1</b> is a total order on options using <b>cmp</b> to compare values wrapped by <b>Some _</b> . <b>None</b> is smaller than <b>Some _</b> values.</p>

 <h3>Converting</h3>
<p><i>val to_result</i> : <b>none:'e -&gt; 'a option -&gt; ('a, 'e) result</b></p>

<p><b>to_result ~none o</b> is <b>Ok v</b> if <b>o</b> is <b>Some v</b> and <b>Error none</b> otherwise.</p>

<p><i>val to_list</i> : <b>'a option -&gt; 'a list</b></p>

<p><b>to_list o</b> is <b>[]</b> if <b>o</b> is <b>None</b> and <b>[v]</b> if <b>o</b> is <b>Some v</b> .</p>

<p><i>val to_seq</i> : <b>'a option -&gt; 'a Seq.t</b></p>

<p><b>to_seq o</b> is <b>o</b> as a sequence. <b>None</b> is the empty sequence and <b>Some v</b> is the singleton sequence containing <b>v</b> .</p>
