---
title: "CamlinternalMenhirLib.EngineTypes.TABLE.Log(3)"
name: "camlinternalmenhirlib-enginetypes-table-log"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-enginetypes-table-log/"
description: "CamlinternalMenhirLib.EngineTypes.TABLE.Log – no description"
---

<p>CamlinternalMenhirLib.EngineTypes.TABLE.Log – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.EngineTypes.TABLE.Log</p> <h2>Documentation</h2>
<p>Module <b>Log</b> <br/> : <b>sig end</b></p>

<p><i>type state</i></p>

<p><i>type terminal</i></p>

<p><i>type production</i></p>

<p><i>val state</i> : <b>state -&gt; unit</b></p>

<p><i>val shift</i> : <b>terminal -&gt;</b> <b>state -&gt; unit</b></p>

<p><i>val reduce_or_accept</i> : <b>production -&gt; unit</b></p>

<p><i>val lookahead_token</i> : <b>terminal -&gt;</b> <b>Lexing.position -&gt; Lexing.position -&gt; unit</b></p>

<p><i>val initiating_error_handling</i> : <b>unit -&gt; unit</b></p>

<p><i>val resuming_error_handling</i> : <b>unit -&gt; unit</b></p>

<p><i>val handling_error</i> : <b>state -&gt; unit</b></p>
