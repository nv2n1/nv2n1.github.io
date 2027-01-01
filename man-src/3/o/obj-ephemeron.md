---
title: "Obj.Ephemeron(3)"
name: "obj-ephemeron"
section: "3"
letter: "o"
url: "/docs/linux/man/3-obj-ephemeron/"
description: "Obj.Ephemeron – no description"
---

<p>Obj.Ephemeron – no description</p> <h2>Module</h2>
<p>Module Obj.Ephemeron</p> <h2>Documentation</h2>
<p>Module <b>Ephemeron</b> <br/> : <b>sig end</b></p>

<p>Ephemeron with arbitrary arity and untyped</p>
<p><i>type obj_t</i> = <b>Obj.t</b></p>

<p>alias for <b>Obj.t</b></p>

<p><i>type t</i></p>

<p>an ephemeron cf <b>Obj.Ephemeron</b></p>

<p><i>val create</i> : <b>int -&gt; t</b></p>

<p><b>create n</b> returns an ephemeron with <b>n</b> keys. All the keys and the data are initially empty. The argument <b>n</b> must be between zero and <b>Obj.Ephemeron.max_ephe_length</b> (limits included).</p>

<p><i>val length</i> : <b>t -&gt; int</b></p>
<p>return the number of keys</p>

<p><i>val get_key</i> : <b>t -&gt; int -&gt; obj_t option</b></p>

<p><i>val get_key_copy</i> : <b>t -&gt; int -&gt; obj_t option</b></p>

<p><i>val set_key</i> : <b>t -&gt; int -&gt; obj_t -&gt; unit</b></p>

<p><i>val unset_key</i> : <b>t -&gt; int -&gt; unit</b></p>

<p><i>val check_key</i> : <b>t -&gt; int -&gt; bool</b></p>

<p><i>val blit_key</i> : <b>t -&gt; int -&gt; t -&gt; int -&gt; int -&gt; unit</b></p>

<p><i>val get_data</i> : <b>t -&gt; obj_t option</b></p>

<p><i>val get_data_copy</i> : <b>t -&gt; obj_t option</b></p>

<p><i>val set_data</i> : <b>t -&gt; obj_t -&gt; unit</b></p>

<p><i>val unset_data</i> : <b>t -&gt; unit</b></p>

<p><i>val check_data</i> : <b>t -&gt; bool</b></p>

<p><i>val blit_data</i> : <b>t -&gt; t -&gt; unit</b></p>

<p><i>val max_ephe_length</i> : <b>int</b></p>
<p>Maximum length of an ephemeron, ie the maximum number of keys an ephemeron could contain</p>
