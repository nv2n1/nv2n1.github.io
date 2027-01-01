---
title: "Identifiable.Set(3)"
name: "identifiable-set"
section: "3"
letter: "i"
url: "/docs/linux/man/3-identifiable-set/"
description: "Identifiable.Set – no description"
---

<p>Identifiable.Set – no description</p> <h2>Module type</h2>
<p>Module type Identifiable.Set</p> <h2>Documentation</h2>
<p>Module type <b>Set</b> <br/> = <b>sig end</b></p>

<p><i>module T :</i> <b>Set.OrderedType</b></p>

<p><i>include Set.S</i></p>

<p><i>val output</i> : <b>out_channel -&gt; t -&gt; unit</b></p>

<p><i>val print</i> : <b>Format.formatter -&gt; t -&gt; unit</b></p>

<p><i>val to_string</i> : <b>t -&gt; string</b></p>

<p><i>val of_list</i> : <b>elt list -&gt; t</b></p>

<p><i>val map</i> : <b>(elt -&gt; elt) -&gt; t -&gt; t</b></p>
