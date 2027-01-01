---
title: "Diffing.Define.Left_variadic(3)"
name: "diffing-define-left_variadic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-diffing-define-left_variadic/"
description: "Diffing.Define.Left_variadic – Variadic diffing"
---

<p>Diffing.Define.Left_variadic – Variadic diffing</p> <h2>Module</h2>
<p>Module Diffing.Define.Left_variadic</p> <h2>Documentation</h2>
<p>Module <b>Left_variadic</b> <br/> : <b>sig end -&gt; S</b></p>

 <h3>Variadic diffing</h3>
<p>Variadic diffing allows to expand the lists being diffed during diffing. in one specific direction.</p>

<p><b>Parameters:</b></p>
<p>&quot;*&quot;</p>
<p><b>sig end</b></p>

<p><i>val diff</i> : <b>D.state -&gt; D.left array -&gt; D.right array -&gt; Diffing.Define.patch</b></p>

<p><b>diff state l r</b> computes the optimal patch between <b>l</b> and <b>r</b> , using the initial state <b>state</b> .</p>
