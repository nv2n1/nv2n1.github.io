---
title: "Diffing.Define.S(3)"
name: "diffing-define-s"
section: "3"
letter: "d"
url: "/docs/linux/man/3-diffing-define-s/"
description: "Diffing.Define.S – no description"
---

<p>Diffing.Define.S – no description</p> <h2>Module type</h2>
<p>Module type Diffing.Define.S</p> <h2>Documentation</h2>
<p>Module type <b>S</b> <br/> = <b>sig end</b></p>

<p><i>val diff</i> : <b>D.state -&gt; D.left array -&gt; D.right array -&gt; Diffing.Define.patch</b></p>

<p><b>diff state l r</b> computes the optimal patch between <b>l</b> and <b>r</b> , using the initial state <b>state</b> .</p>
