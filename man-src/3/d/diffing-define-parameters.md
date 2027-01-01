---
title: "Diffing.Define.Parameters(3)"
name: "diffing-define-parameters"
section: "3"
letter: "d"
url: "/docs/linux/man/3-diffing-define-parameters/"
description: "Diffing.Define.Parameters – no description"
---

<p>Diffing.Define.Parameters – no description</p> <h2>Module type</h2>
<p>Module type Diffing.Define.Parameters</p> <h2>Documentation</h2>
<p>Module type <b>Parameters</b> <br/> = <b>sig end</b></p>

<p><i>type update_result</i></p>

<p><i>val weight</i> : <b>Diffing.Define.change -&gt; int</b></p>

<p><b>weight ch</b> returns the weight of the change <b>ch</b> . Used to find the smallest patch.</p>

<p><i>val test</i> : <b>D.state -&gt; D.left -&gt; D.right -&gt; (D.eq, D.diff) result</b></p>

<p><b>test st xl xr</b> tests if the elements <b>xl</b> and <b>xr</b> are co mpatible ( <b>Ok</b> ) or not ( <b>Error</b> ).</p>

<p><i>val update</i> : <b>Diffing.Define.change -&gt; D.state -&gt; update_result</b></p>

<p><b>update ch st</b> returns the new state after applying a change. The <b>update_result</b> type also contains expansions in the variadic case.</p>
