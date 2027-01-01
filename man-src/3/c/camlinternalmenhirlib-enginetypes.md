---
title: "CamlinternalMenhirLib.EngineTypes(3)"
name: "camlinternalmenhirlib-enginetypes"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-enginetypes/"
description: "CamlinternalMenhirLib.EngineTypes – no description"
---

<p>CamlinternalMenhirLib.EngineTypes – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.EngineTypes</p> <h2>Documentation</h2>
<p>Module <b>EngineTypes</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>('state, 'semantic_value)</b> <i>stack</i> = { <br/> state : <b>'state</b> ; <br/> semv : <b>'semantic_value</b> ; <br/> startp : <b>Lexing.position</b> ; <br/> endp : <b>Lexing.position</b> ; <br/> next : <b>('state, 'semantic_value) stack</b> ; <br/> }</p>

<p><i>type</i> <b>('state, 'semantic_value, 'token)</b> <i>env</i> = { <br/> error : <b>bool</b> ; <br/> triple : <b>'token * Lexing.position * Lexing.position</b> ; <br/> stack : <b>('state, 'semantic_value) stack</b> ; <br/> current : <b>'state</b> ; <br/> }</p>

<p><i>module type LOG =</i> <b>sig end</b></p>

<p><i>module type TABLE =</i> <b>sig end</b></p>

<p><i>module type MONOLITHIC_ENGINE =</i> <b>sig end</b></p>

<p><i>module type INCREMENTAL_ENGINE_START =</i> <b>sig end</b></p>

<p><i>module type ENGINE =</i> <b>sig end</b></p>
