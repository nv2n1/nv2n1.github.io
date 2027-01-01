---
title: "CamlinternalMenhirLib.InspectionTableInterpreter.Make(3)"
name: "camlinternalmenhirlib-inspectiontableinterpreter-make"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-inspectiontableinterpreter-make/"
description: "CamlinternalMenhirLib.InspectionTableInterpreter.Make – no description"
---

<p>CamlinternalMenhirLib.InspectionTableInterpreter.Make – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.InspectionTableInterpreter.Make</p> <h2>Documentation</h2>
<p>Module <b>Make</b> <br/> : <b>(TT : TableFormat.TABLES) (IT : sig end) (ET : sig end) (E : sig end) -&gt;</b> <b>sig end</b></p>

<p><b>Parameters:</b></p>
<p>&quot;TT&quot;</p>
<p><b>CamlinternalMenhirLib.TableFormat.TABLES</b></p>

<p>&quot;IT&quot;</p>
<p><b>sig end</b></p>

<p>&quot;ET&quot;</p>
<p><b>sig end</b></p>

<p>&quot;E&quot;</p>
<p><b>sig end</b></p>

<p><i>include CamlinternalMenhirLib.IncrementalEngine.SYMBOLS</i></p>

<p><i>type</i> <b>'a</b> <i>lr1state</i></p>

<p><i>type production</i></p>

<p><i>type item</i> = <b>production * int</b></p>

<p><i>val compare_terminals</i> : <b>'a terminal -&gt; 'b terminal -&gt; int</b></p>

<p><i>val compare_nonterminals</i> : <b>'a nonterminal -&gt; 'b nonterminal -&gt; int</b></p>

<p><i>val compare_symbols</i> : <b>xsymbol -&gt; xsymbol -&gt; int</b></p>

<p><i>val compare_productions</i> : <b>production -&gt;</b> <b>production -&gt; int</b></p>

<p><i>val compare_items</i> : <b>item -&gt;</b> <b>item -&gt; int</b></p>

<p><i>val incoming_symbol</i> : <b>'a lr1state -&gt; 'a symbol</b></p>

<p><i>val items</i> : <b>'a lr1state -&gt;</b> <b>item list</b></p>

<p><i>val lhs</i> : <b>production -&gt; xsymbol</b></p>

<p><i>val rhs</i> : <b>production -&gt; xsymbol list</b></p>

<p><i>val nullable</i> : <b>'a nonterminal -&gt; bool</b></p>

<p><i>val first</i> : <b>'a nonterminal -&gt; 'b terminal -&gt; bool</b></p>

<p><i>val xfirst</i> : <b>xsymbol -&gt; 'a terminal -&gt; bool</b></p>

<p><i>val foreach_terminal</i> : <b>(xsymbol -&gt; 'a -&gt; 'a) -&gt; 'a -&gt; 'a</b></p>

<p><i>val foreach_terminal_but_error</i> : <b>(xsymbol -&gt; 'a -&gt; 'a) -&gt; 'a -&gt; 'a</b></p>

<p><i>type</i> <b>'a</b> <i>env</i></p>

<p><i>val feed</i> : <b>'a symbol -&gt;</b> <b>CamlinternalMenhirLib.IncrementalEngine.position -&gt;</b> <b>'a -&gt;</b> <b>CamlinternalMenhirLib.IncrementalEngine.position -&gt;</b> <b>'b env -&gt;</b> <b>'b env</b></p>
