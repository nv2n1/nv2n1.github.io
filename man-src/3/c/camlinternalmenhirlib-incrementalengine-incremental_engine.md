---
title: "CamlinternalMenhirLib.IncrementalEngine.INCREMENTAL_ENGINE(3)"
name: "camlinternalmenhirlib-incrementalengine-incremental_engine"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-incrementalengine-incremental_engine/"
description: "CamlinternalMenhirLib.IncrementalEngine.INCREMENTAL_ENGINE – no description"
---

<p>CamlinternalMenhirLib.IncrementalEngine.INCREMENTAL_ENGINE – no description</p> <h2>Module type</h2>
<p>Module type CamlinternalMenhirLib.IncrementalEngine.INCREMENTAL_ENGINE</p> <h2>Documentation</h2>
<p>Module type <b>INCREMENTAL_ENGINE</b> <br/> = <b>sig end</b></p>

<p><i>type token</i></p>

<p><i>type production</i></p>

<p><i>type</i> <b>'a</b> <i>env</i></p>

<p><i>type</i> <b>'a</b> <i>checkpoint</i> = private <br/> | InputNeeded <b>of</b> <b>'a env</b> <br/> | Shifting <b>of</b> <b>'a env</b> <b>* 'a env *</b> <b>bool</b> <br/> | AboutToReduce <b>of</b> <b>'a env</b> <b>* production</b> <br/> | HandlingError <b>of</b> <b>'a env</b> <br/> | Accepted <b>of</b> <b>'a</b> <br/> | Rejected</p>

<p><i>val offer</i> : <b>'a checkpoint -&gt;</b> <b>token *</b> <b>CamlinternalMenhirLib.IncrementalEngine.position *</b> <b>CamlinternalMenhirLib.IncrementalEngine.position -&gt;</b> <b>'a checkpoint</b></p>

<p><i>type strategy</i> = <b>[ `Legacy | `Simplified ]</b></p>

<p><i>val resume</i> : <b>?strategy:strategy -&gt;</b> <b>'a checkpoint -&gt;</b> <b>'a checkpoint</b></p>

<p><i>type supplier</i> = <b>unit -&gt;</b> <b>token *</b> <b>CamlinternalMenhirLib.IncrementalEngine.position *</b> <b>CamlinternalMenhirLib.IncrementalEngine.position</b></p>

<p><i>val lexer_lexbuf_to_supplier</i> : <b>(Lexing.lexbuf -&gt;</b> <b>token) -&gt;</b> <b>Lexing.lexbuf -&gt;</b> <b>supplier</b></p>

<p><i>val loop</i> : <b>?strategy:strategy -&gt;</b> <b>supplier -&gt;</b> <b>'a checkpoint -&gt;</b> <b>'a</b></p>

<p><i>val loop_handle</i> : <b>('a -&gt; 'answer) -&gt;</b> <b>('a checkpoint -&gt;</b> <b>'answer) -&gt;</b> <b>supplier -&gt;</b> <b>'a checkpoint -&gt;</b> <b>'answer</b></p>

<p><i>val loop_handle_undo</i> : <b>('a -&gt; 'answer) -&gt;</b> <b>('a checkpoint -&gt;</b> <b>'a checkpoint -&gt;</b> <b>'answer) -&gt;</b> <b>supplier -&gt;</b> <b>'a checkpoint -&gt;</b> <b>'answer</b></p>

<p><i>val shifts</i> : <b>'a checkpoint -&gt;</b> <b>'a env option</b></p>

<p><i>val acceptable</i> : <b>'a checkpoint -&gt;</b> <b>token -&gt;</b> <b>CamlinternalMenhirLib.IncrementalEngine.position -&gt; bool</b></p>

<p><i>type</i> <b>'a</b> <i>lr1state</i></p>

<p><i>val number</i> : <b>'a lr1state -&gt; int</b></p>

<p><i>val production_index</i> : <b>production -&gt; int</b></p>

<p><i>val find_production</i> : <b>int -&gt; production</b></p>

<p><i>type element</i> = <br/> | Element <b>:</b> <b>'a lr1state * 'a</b> <b>* CamlinternalMenhirLib.IncrementalEngine.position</b> <b>* CamlinternalMenhirLib.IncrementalEngine.position</b> <b>-&gt;</b> <b>element</b></p>

<p><i>type stack</i> = <b>element</b> <b>CamlinternalMenhirLib.General.stream</b></p>

<p><i>val stack</i> : <b>'a env -&gt;</b> <b>stack</b></p>

<p><i>val top</i> : <b>'a env -&gt;</b> <b>element option</b></p>

<p><i>val pop_many</i> : <b>int -&gt;</b> <b>'a env -&gt;</b> <b>'a env option</b></p>

<p><i>val get</i> : <b>int -&gt;</b> <b>'a env -&gt;</b> <b>element option</b></p>

<p><i>val current_state_number</i> : <b>'a env -&gt; int</b></p>

<p><i>val equal</i> : <b>'a env -&gt;</b> <b>'a env -&gt; bool</b></p>

<p><i>val positions</i> : <b>'a env -&gt;</b> <b>CamlinternalMenhirLib.IncrementalEngine.position *</b> <b>CamlinternalMenhirLib.IncrementalEngine.position</b></p>

<p><i>val env_has_default_reduction</i> : <b>'a env -&gt; bool</b></p>

<p><i>val state_has_default_reduction</i> : <b>'a lr1state -&gt;</b> <b>bool</b></p>

<p><i>val pop</i> : <b>'a env -&gt;</b> <b>'a env option</b></p>

<p><i>val force_reduction</i> : <b>production -&gt;</b> <b>'a env -&gt;</b> <b>'a env</b></p>

<p><i>val input_needed</i> : <b>'a env -&gt;</b> <b>'a checkpoint</b></p>
