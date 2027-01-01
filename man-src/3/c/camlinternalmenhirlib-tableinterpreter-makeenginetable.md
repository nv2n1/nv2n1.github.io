---
title: "CamlinternalMenhirLib.TableInterpreter.MakeEngineTable(3)"
name: "camlinternalmenhirlib-tableinterpreter-makeenginetable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-tableinterpreter-makeenginetable/"
description: "CamlinternalMenhirLib.TableInterpreter.MakeEngineTable – no description"
---

<p>CamlinternalMenhirLib.TableInterpreter.MakeEngineTable – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.TableInterpreter.MakeEngineTable</p> <h2>Documentation</h2>
<p>Module <b>MakeEngineTable</b> <br/> : <b>(T : TableFormat.TABLES) -&gt; sig end</b></p>

<p><b>Parameters:</b></p>
<p>&quot;T&quot;</p>
<p><b>CamlinternalMenhirLib.TableFormat.TABLES</b></p>

<p><i>type state</i></p>

<p><i>val number</i> : <b>state -&gt; int</b></p>

<p><i>type token</i></p>

<p><i>type terminal</i></p>

<p><i>type nonterminal</i></p>

<p><i>type semantic_value</i></p>

<p><i>val token2terminal</i> : <b>token -&gt;</b> <b>terminal</b></p>

<p><i>val token2value</i> : <b>token -&gt;</b> <b>semantic_value</b></p>

<p><i>val error_terminal</i> : <b>terminal</b></p>

<p><i>val error_value</i> : <b>semantic_value</b></p>

<p><i>val foreach_terminal</i> : <b>(terminal -&gt; 'a -&gt; 'a) -&gt; 'a -&gt; 'a</b></p>

<p><i>type production</i></p>

<p><i>val production_index</i> : <b>production -&gt; int</b></p>

<p><i>val find_production</i> : <b>int -&gt; production</b></p>

<p><i>val default_reduction</i> : <b>state -&gt;</b> <b>('env -&gt; production -&gt; 'answer) -&gt;</b> <b>('env -&gt; 'answer) -&gt; 'env -&gt; 'answer</b></p>

<p><i>val action</i> : <b>state -&gt;</b> <b>terminal -&gt;</b> <b>semantic_value -&gt;</b> <b>('env -&gt;</b> <b>bool -&gt;</b> <b>terminal -&gt;</b> <b>semantic_value -&gt;</b> <b>state -&gt; 'answer) -&gt;</b> <b>('env -&gt; production -&gt; 'answer) -&gt;</b> <b>('env -&gt; 'answer) -&gt; 'env -&gt; 'answer</b></p>

<p><i>val maybe_shift_t</i> : <b>state -&gt;</b> <b>terminal -&gt;</b> <b>state option</b></p>

<p><b>maybe_shift_t s t</b> determines whether there exists a transition out of the state <b>s</b> , labeled with the terminal symbol <b>t</b> , to some state <b>s'</b> . If so, it returns <b>Some s'</b> . Otherwise, it returns <b>None</b> .</p>

<p><i>val may_reduce_prod</i> : <b>state -&gt;</b> <b>terminal -&gt;</b> <b>production -&gt; bool</b></p>

<p><b>may_reduce_prod s t prod</b> determines whether in the state <b>s</b> , with lookahead symbol <b>t</b> , the automaton reduces production <b>prod</b> . This test accounts for the possible existence of a default reduction.</p>

<p><i>val goto_nt</i> : <b>state -&gt;</b> <b>nonterminal -&gt;</b> <b>state</b></p>

<p><i>val goto_prod</i> : <b>state -&gt;</b> <b>production -&gt;</b> <b>state</b></p>

<p><i>val maybe_goto_nt</i> : <b>state -&gt;</b> <b>nonterminal -&gt;</b> <b>state option</b></p>

<p><i>val lhs</i> : <b>production -&gt;</b> <b>nonterminal</b></p>

<p><i>val is_start</i> : <b>production -&gt; bool</b></p>

<p><i>exception Error</i></p>

<p><i>type semantic_action</i> = <b>(state,</b> <b>semantic_value,</b> <b>token)</b> <b>CamlinternalMenhirLib.EngineTypes.env -&gt;</b> <b>(state,</b> <b>semantic_value)</b> <b>CamlinternalMenhirLib.EngineTypes.stack</b></p>

<p><i>val semantic_action</i> : <b>production -&gt;</b> <b>semantic_action</b></p>

<p><i>val may_reduce</i> : <b>state -&gt;</b> <b>production -&gt; bool</b></p>

<p><i>val log</i> : <b>bool</b></p>

<p><i>module Log :</i> <b>sig end</b></p>
