---
title: "Diffing.Define.Right_variadic(3)"
name: "diffing-define-right_variadic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-diffing-define-right_variadic/"
description: "Diffing.Define.Right_variadic – no description"
---

<p>Diffing.Define.Right_variadic – no description</p> <h2>Module</h2>
<p>Module Diffing.Define.Right_variadic</p> <h2>Documentation</h2>
<p>Module <b>Right_variadic</b> <br/> : <b>sig end -&gt; S</b></p>

<p><b>Parameters:</b></p>
<p>&quot;*&quot;</p>
<p><b>sig end</b></p>

<p><i>val diff</i> : <b>D.state -&gt; D.left array -&gt; D.right array -&gt; Diffing.Define.patch</b></p>

<p><b>diff state l r</b> computes the optimal patch between <b>l</b> and <b>r</b> , using the initial state <b>state</b> .</p>
