---
title: "Stdlib.Unit(3)"
name: "stdlib-unit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-unit/"
description: "Stdlib.Unit – no description"
---

<p>Stdlib.Unit – no description</p> <h2>Module</h2>
<p>Module Stdlib.Unit</p> <h2>Documentation</h2>
<p>Module <b>Unit</b> <br/> : <b>(module Stdlib__Unit)</b></p>

 <h3>The unit type</h3>
<p><i>type t</i> = <b>unit</b> = <br/> | ()</p>

<p>The unit type.</p>
<p>The constructor <b>()</b> is included here so that it has a path, but it is not intended to be used in user-defined data types.</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>

<p><b>equal u1 u2</b> is <b>true</b> .</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>

<p><b>compare u1 u2</b> is <b>0</b> .</p>

<p><i>val to_string</i> : <b>t -&gt; string</b></p>

<p><b>to_string b</b> is <b>&quot;()&quot;</b> .</p>
