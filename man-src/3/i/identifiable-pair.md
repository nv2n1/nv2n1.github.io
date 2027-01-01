---
title: "Identifiable.Pair(3)"
name: "identifiable-pair"
section: "3"
letter: "i"
url: "/docs/linux/man/3-identifiable-pair/"
description: "Identifiable.Pair – no description"
---

<p>Identifiable.Pair – no description</p> <h2>Module</h2>
<p>Module Identifiable.Pair</p> <h2>Documentation</h2>
<p>Module <b>Pair</b> <br/> : <b>(A : Thing) (B : Thing) -&gt; sig end</b></p>

<p><b>Parameters:</b></p>
<p>&quot;A&quot;</p>
<p><b>Identifiable.Thing</b></p>

<p>&quot;B&quot;</p>
<p><b>Identifiable.Thing</b></p>

<p><i>type t</i></p>

<p><i>include Hashtbl.HashedType</i></p>

<p><i>include Map.OrderedType</i></p>

<p><i>val output</i> : <b>out_channel -&gt; t -&gt; unit</b></p>

<p><i>val print</i> : <b>Format.formatter -&gt; t -&gt; unit</b></p>
