---
title: "CamlinternalMenhirLib.InspectionTableInterpreter.Symbols(3)"
name: "camlinternalmenhirlib-inspectiontableinterpreter-symbols"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-inspectiontableinterpreter-symbols/"
description: "CamlinternalMenhirLib.InspectionTableInterpreter.Symbols – no description"
---

<p>CamlinternalMenhirLib.InspectionTableInterpreter.Symbols – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.InspectionTableInterpreter.Symbols</p> <h2>Documentation</h2>
<p>Module <b>Symbols</b> <br/> : <b>(T : sig end) -&gt; sig end</b></p>

<p><b>Parameters:</b></p>
<p>&quot;T&quot;</p>
<p><b>sig end</b></p>

<p><i>type</i> <b>'a</b> <i>terminal</i></p>

<p><i>type</i> <b>'a</b> <i>nonterminal</i></p>

<p><i>type</i> <b>'a</b> <i>symbol</i> = <br/> | T <b>:</b> <b>'a0 terminal</b> <b>-&gt;</b> <b>'a0 symbol</b> <br/> | N <b>:</b> <b>'a1 nonterminal</b> <b>-&gt;</b> <b>'a1 symbol</b></p>

<p><i>type xsymbol</i> = <br/> | X <b>:</b> <b>'a symbol</b> <b>-&gt;</b> <b>xsymbol</b></p>
