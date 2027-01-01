---
title: "Strongly_connected_components.Make(3)"
name: "strongly_connected_components-make"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strongly_connected_components-make/"
description: "Strongly_connected_components.Make – no description"
---

<p>Strongly_connected_components.Make – no description</p> <h2>Module</h2>
<p>Module Strongly_connected_components.Make</p> <h2>Documentation</h2>
<p>Module <b>Make</b> <br/> : <b>(Id : Identifiable.S) -&gt; sig end</b></p>

<p><b>Parameters:</b></p>
<p>&quot;Id&quot;</p>
<p><b>Identifiable.S</b></p>

<p><i>module Id :</i> <b>Identifiable.S</b></p>

<p><i>type directed_graph</i> = <b>Id.Set.t Id.Map.t</b></p>

<p>If (a -&gt; set) belongs to the map, it means that there are edges from <b>a</b> to every element of <b>set</b> . It is assumed that no edge points to a vertex not represented in the map.</p>

<p><i>type component</i> = <br/> | Has_loop <b>of</b> <b>Id.t list</b> <br/> | No_loop <b>of</b> <b>Id.t</b></p>

<p><i>val connected_components_sorted_from_roots_to_leaf</i> : <b>directed_graph -&gt;</b> <b>component array</b></p>

<p><i>val component_graph</i> : <b>directed_graph -&gt;</b> <b>(component * int list) array</b></p>
