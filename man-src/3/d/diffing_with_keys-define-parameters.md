---
title: "Diffing_with_keys.Define.Parameters(3)"
name: "diffing_with_keys-define-parameters"
section: "3"
letter: "d"
url: "/docs/linux/man/3-diffing_with_keys-define-parameters/"
description: "Diffing_with_keys.Define.Parameters – no description"
---

<p>Diffing_with_keys.Define.Parameters – no description</p> <h2>Module type</h2>
<p>Module type Diffing_with_keys.Define.Parameters</p> <h2>Documentation</h2>
<p>Module type <b>Parameters</b> <br/> = <b>sig end</b></p>

<p><i>val weight</i> : <b>Diffing_with_keys.Define.change -&gt; int</b></p>

<p><i>val test</i> : <b>D.state -&gt;</b> <b>Diffing_with_keys.Define.left -&gt;</b> <b>Diffing_with_keys.Define.right -&gt;</b> <b>(unit, Diffing_with_keys.Define.diff) result</b></p>

<p><i>val update</i> : <b>Diffing_with_keys.Define.change -&gt; D.state -&gt; D.state</b></p>

<p><i>val key_left</i> : <b>D.left -&gt; string</b></p>

<p><i>val key_right</i> : <b>D.right -&gt; string</b></p>
