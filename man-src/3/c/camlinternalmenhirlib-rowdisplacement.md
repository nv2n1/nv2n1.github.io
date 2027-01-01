---
title: "CamlinternalMenhirLib.RowDisplacement(3)"
name: "camlinternalmenhirlib-rowdisplacement"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-rowdisplacement/"
description: "CamlinternalMenhirLib.RowDisplacement – no description"
---

<p>CamlinternalMenhirLib.RowDisplacement – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.RowDisplacement</p> <h2>Documentation</h2>
<p>Module <b>RowDisplacement</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>'a</b> <i>table</i> = <b>int array * 'a array</b></p>

<p><i>val compress</i> : <b>('a -&gt; 'a -&gt; bool) -&gt;</b> <b>('a -&gt; bool) -&gt;</b> <b>'a -&gt;</b> <b>int -&gt;</b> <b>int -&gt; 'a array array -&gt; 'a table</b></p>

<p><i>val get</i> : <b>'a table -&gt; int -&gt; int -&gt; 'a</b></p>

<p><i>val getget</i> : <b>('displacement -&gt; int -&gt; int) -&gt;</b> <b>('data -&gt; int -&gt; 'a) -&gt; 'displacement * 'data -&gt; int -&gt; int -&gt; 'a</b></p>
