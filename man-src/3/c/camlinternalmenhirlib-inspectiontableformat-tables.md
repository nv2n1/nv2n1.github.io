---
title: "CamlinternalMenhirLib.InspectionTableFormat.TABLES(3)"
name: "camlinternalmenhirlib-inspectiontableformat-tables"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-inspectiontableformat-tables/"
description: "CamlinternalMenhirLib.InspectionTableFormat.TABLES – no description"
---

<p>CamlinternalMenhirLib.InspectionTableFormat.TABLES – no description</p> <h2>Module type</h2>
<p>Module type CamlinternalMenhirLib.InspectionTableFormat.TABLES</p> <h2>Documentation</h2>
<p>Module type <b>TABLES</b> <br/> = <b>sig end</b></p>

<p><i>include CamlinternalMenhirLib.IncrementalEngine.SYMBOLS</i></p>

<p><i>type</i> <b>'a</b> <i>lr1state</i></p>

<p><i>val terminal</i> : <b>int -&gt; xsymbol</b></p>

<p><i>val nonterminal</i> : <b>int -&gt; xsymbol</b></p>

<p><i>val rhs</i> : <b>CamlinternalMenhirLib.PackedIntArray.t *</b> <b>CamlinternalMenhirLib.PackedIntArray.t</b></p>

<p><i>val lr0_core</i> : <b>CamlinternalMenhirLib.PackedIntArray.t</b></p>

<p><i>val lr0_items</i> : <b>CamlinternalMenhirLib.PackedIntArray.t *</b> <b>CamlinternalMenhirLib.PackedIntArray.t</b></p>

<p><i>val lr0_incoming</i> : <b>CamlinternalMenhirLib.PackedIntArray.t</b></p>

<p><i>val nullable</i> : <b>string</b></p>

<p><i>val first</i> : <b>int * string</b></p>
