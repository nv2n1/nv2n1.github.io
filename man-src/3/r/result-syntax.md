---
title: "Result.Syntax(3)"
name: "result-syntax"
section: "3"
letter: "r"
url: "/docs/linux/man/3-result-syntax/"
description: "Result.Syntax – Binding operators."
---

<p>Result.Syntax – Binding operators.</p> <h2>Module</h2>
<p>Module Result.Syntax</p> <h2>Documentation</h2>
<p>Module <b>Syntax</b> <br/> : <b>sig end</b></p>

<p>Binding operators.</p>

<p><b>Since</b> 5.4</p>

<p><i>val ( let* )</i> : <b>('a, 'e) result -&gt;</b> <b>('a -&gt; ('b, 'e) result) -&gt; ('b, 'e) result</b></p>

<p><b>( let* )</b> is <b>Result.bind</b> .</p>

<p><i>val ( and* )</i> : <b>('a, 'e) result -&gt;</b> <b>('b, 'e) result -&gt; ('a * 'b, 'e) result</b></p>

<p><b>( and* )</b> is <b>Result.product</b> .</p>

<p><i>val let+</i> : <b>('a, 'e) result -&gt; ('a -&gt; 'b) -&gt; ('b, 'e) result</b></p>

<p><b>( let+ )</b> is <b>Result.map</b> .</p>

<p><i>val and+</i> : <b>('a, 'e) result -&gt;</b> <b>('b, 'e) result -&gt; ('a * 'b, 'e) result</b></p>

<p><b>( and+ )</b> is <b>Result.product</b> .</p>
