---
title: "CamlinternalMenhirLib.EngineTypes.MONOLITHIC_ENGINE(3)"
name: "camlinternalmenhirlib-enginetypes-monolithic_engine"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-enginetypes-monolithic_engine/"
description: "CamlinternalMenhirLib.EngineTypes.MONOLITHIC_ENGINE – no description"
---

<p>CamlinternalMenhirLib.EngineTypes.MONOLITHIC_ENGINE – no description</p> <h2>Module type</h2>
<p>Module type CamlinternalMenhirLib.EngineTypes.MONOLITHIC_ENGINE</p> <h2>Documentation</h2>
<p>Module type <b>MONOLITHIC_ENGINE</b> <br/> = <b>sig end</b></p>

<p><i>type state</i></p>

<p><i>type token</i></p>

<p><i>type semantic_value</i></p>

<p><i>exception Error</i></p>

<p><i>val entry</i> : <b>[ `Legacy | `Simplified ] -&gt;</b> <b>state -&gt;</b> <b>(Lexing.lexbuf -&gt;</b> <b>token) -&gt;</b> <b>Lexing.lexbuf -&gt;</b> <b>semantic_value</b></p>
