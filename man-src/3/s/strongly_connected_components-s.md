---
title: "Strongly_connected_components.S(3)"
name: "strongly_connected_components-s"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strongly_connected_components-s/"
description: "Strongly_connected_components.S – no description"
---

<p>Strongly_connected_components.S – no description</p> <h2>Module type</h2>
<p>Module type Strongly_connected_components.S</p> <h2>Documentation</h2>
<p>Module type <b>S</b> <br/> = <b>sig end</b></p>

<p><i>module Id :</i> <b>Identifiable.S</b></p>

<p><i>type directed_graph</i> = <b>Id.Set.t Id.Map.t</b></p>

<p>If (a -&gt; set) belongs to the map, it means that there are edges from <b>a</b> to every element of <b>set</b> . It is assumed that no edge points to a vertex not represented in the map.</p>

<p><i>type component</i> = <br/> | Has_loop <b>of</b> <b>Id.t list</b> <br/> | No_loop <b>of</b> <b>Id.t</b></p>

<p><i>val connected_components_sorted_from_roots_to_leaf</i> : <b>directed_graph -&gt;</b> <b>component array</b></p>

<p><i>val component_graph</i> : <b>directed_graph -&gt;</b> <b>(component * int list) array</b></p>
