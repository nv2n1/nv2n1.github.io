---
title: "CamlinternalMenhirLib.TableFormat.TABLES(3)"
name: "camlinternalmenhirlib-tableformat-tables"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-tableformat-tables/"
description: "CamlinternalMenhirLib.TableFormat.TABLES – no description"
---

<p>CamlinternalMenhirLib.TableFormat.TABLES – no description</p> <h2>Module type</h2>
<p>Module type CamlinternalMenhirLib.TableFormat.TABLES</p> <h2>Documentation</h2>
<p>Module type <b>TABLES</b> <br/> = <b>sig end</b></p>

<p><i>type token</i></p>

<p><i>val token2terminal</i> : <b>token -&gt; int</b></p>

<p><i>val error_terminal</i> : <b>int</b></p>

<p><i>val token2value</i> : <b>token -&gt; Obj.t</b></p>

<p><i>val default_reduction</i> : <b>CamlinternalMenhirLib.PackedIntArray.t</b></p>

<p><i>val error</i> : <b>int * string</b></p>

<p><i>val action</i> : <b>CamlinternalMenhirLib.PackedIntArray.t *</b> <b>CamlinternalMenhirLib.PackedIntArray.t</b></p>

<p><i>val lhs</i> : <b>CamlinternalMenhirLib.PackedIntArray.t</b></p>

<p><i>val goto</i> : <b>CamlinternalMenhirLib.PackedIntArray.t *</b> <b>CamlinternalMenhirLib.PackedIntArray.t</b></p>

<p><i>val start</i> : <b>int</b></p>

<p><i>val semantic_action</i> : <b>((int, Obj.t, token)</b> <b>CamlinternalMenhirLib.EngineTypes.env -&gt;</b> <b>(int, Obj.t) CamlinternalMenhirLib.EngineTypes.stack)</b> <b>array</b></p>

<p><i>exception Error</i></p>

<p><i>val trace</i> : <b>(string array * string array) option</b></p>
