---
title: "Identifiable.Thing(3)"
name: "identifiable-thing"
section: "3"
letter: "i"
url: "/docs/linux/man/3-identifiable-thing/"
description: "Identifiable.Thing – no description"
---

<p>Identifiable.Thing – no description</p> <h2>Module type</h2>
<p>Module type Identifiable.Thing</p> <h2>Documentation</h2>
<p>Module type <b>Thing</b> <br/> = <b>sig end</b></p>

<p><i>type t</i></p>

<p><i>include Hashtbl.HashedType</i></p>

<p><i>include Map.OrderedType</i></p>

<p><i>val output</i> : <b>out_channel -&gt; t -&gt; unit</b></p>

<p><i>val print</i> : <b>Format.formatter -&gt; t -&gt; unit</b></p>
