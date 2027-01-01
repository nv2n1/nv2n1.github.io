---
title: "CamlinternalMenhirLib.LinearizedArray(3)"
name: "camlinternalmenhirlib-linearizedarray"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-linearizedarray/"
description: "CamlinternalMenhirLib.LinearizedArray – no description"
---

<p>CamlinternalMenhirLib.LinearizedArray – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.LinearizedArray</p> <h2>Documentation</h2>
<p>Module <b>LinearizedArray</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>'a</b> <i>t</i> = <b>'a array * int array</b></p>

<p><i>val make</i> : <b>'a array array -&gt; 'a t</b></p>

<p><i>val read</i> : <b>'a t -&gt; int -&gt; int -&gt; 'a</b></p>

<p><i>val write</i> : <b>'a t -&gt; int -&gt; int -&gt; 'a -&gt; unit</b></p>

<p><i>val length</i> : <b>'a t -&gt; int</b></p>

<p><i>val row_length</i> : <b>'a t -&gt; int -&gt; int</b></p>

<p><i>val read_row</i> : <b>'a t -&gt; int -&gt; 'a list</b></p>

<p><i>val row_length_via</i> : <b>(int -&gt; int) -&gt; int -&gt; int</b></p>

<p><i>val read_via</i> : <b>(int -&gt; 'a) -&gt; (int -&gt; int) -&gt; int -&gt; int -&gt; 'a</b></p>

<p><i>val read_row_via</i> : <b>(int -&gt; 'a) -&gt; (int -&gt; int) -&gt; int -&gt; 'a list</b></p>
