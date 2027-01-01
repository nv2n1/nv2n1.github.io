---
title: "CamlinternalMenhirLib.Convert(3)"
name: "camlinternalmenhirlib-convert"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-convert/"
description: "CamlinternalMenhirLib.Convert – no description"
---

<p>CamlinternalMenhirLib.Convert – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.Convert</p> <h2>Documentation</h2>
<p>Module <b>Convert</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>('token, 'semantic_value)</b> <i>traditional</i> = <b>(Lexing.lexbuf -&gt; 'token) -&gt; Lexing.lexbuf -&gt; 'semantic_value</b></p>

<p><i>type</i> <b>('token, 'semantic_value)</b> <i>revised</i> = <b>(unit -&gt; 'token) -&gt; 'semantic_value</b></p>

<p><i>val traditional2revised</i> : <b>('token -&gt; 'raw_token) -&gt;</b> <b>('token -&gt; Lexing.position) -&gt;</b> <b>('token -&gt; Lexing.position) -&gt;</b> <b>('raw_token, 'semantic_value) traditional -&gt;</b> <b>('token, 'semantic_value) revised</b></p>

<p><i>val revised2traditional</i> : <b>('raw_token -&gt; Lexing.position -&gt; Lexing.position -&gt; 'token) -&gt;</b> <b>('token, 'semantic_value) revised -&gt;</b> <b>('raw_token, 'semantic_value) traditional</b></p>

<p><i>module Simplified :</i> <b>sig end</b></p>
