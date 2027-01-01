---
title: "Obj(3)"
name: "obj"
section: "3"
letter: "o"
url: "/docs/linux/man/3-obj/"
description: "Obj – Operations on internal representations of values."
---

<p>Obj – Operations on internal representations of values.</p> <h2>Module</h2>
<p>Module Obj</p> <h2>Documentation</h2>
<p>Module <b>Obj</b> <br/> : <b>sig end</b></p>

<p>Operations on internal representations of values.</p>
<p>Not for the casual user.</p>

<p><i>type t</i></p>

<p><i>type raw_data</i> = <b>nativeint</b></p>

<p><i>val repr</i> : <b>'a -&gt; t</b></p>

<p><i>val obj</i> : <b>t -&gt; 'a</b></p>

<p><i>val magic</i> : <b>'a -&gt; 'b</b></p>

<p><i>val is_block</i> : <b>t -&gt; bool</b></p>

<p><i>val is_int</i> : <b>t -&gt; bool</b></p>

<p><i>val tag</i> : <b>t -&gt; int</b></p>

<p><i>val size</i> : <b>t -&gt; int</b></p>

<p><i>val reachable_words</i> : <b>t -&gt; int</b></p>
<p>Computes the total size (in words, including the headers) of all heap blocks accessible from the argument. Statically allocated blocks are included.</p>

<p><b>Since</b> 4.04</p>

<p><i>val field</i> : <b>t -&gt; int -&gt; t</b></p>

<p><i>val set_field</i> : <b>t -&gt; int -&gt; t -&gt; unit</b></p>
<p>When using flambda:</p>

<p><b>set_field</b> MUST NOT be called on immutable blocks. (Blocks allocated in C stubs, or with <b>new_block</b> below, are always considered mutable.)</p>
<p>The same goes for <b>set_double_field</b> .</p>
<p>For experts only: <b>set_field</b> et al can be made safe by first wrapping the block in <b>Sys.opaque_identity</b> , so any information about its contents will not be propagated.</p>

<p><i>val double_field</i> : <b>t -&gt; int -&gt; float</b></p>

<p><i>val set_double_field</i> : <b>t -&gt; int -&gt; float -&gt; unit</b></p>

<p><i>val raw_field</i> : <b>t -&gt; int -&gt; raw_data</b></p>

<p><i>val set_raw_field</i> : <b>t -&gt; int -&gt; raw_data -&gt; unit</b></p>

<p><i>val new_block</i> : <b>int -&gt; int -&gt; t</b></p>

<p><i>val dup</i> : <b>t -&gt; t</b></p>

<p><i>val add_offset</i> : <b>t -&gt; Int32.t -&gt; t</b></p>

<p><i>val with_tag</i> : <b>int -&gt; t -&gt; t</b></p>

<p><i>val first_non_constant_constructor_tag</i> : <b>int</b></p>

<p><i>val last_non_constant_constructor_tag</i> : <b>int</b></p>

<p><i>val forcing_tag</i> : <b>int</b></p>

<p><i>val cont_tag</i> : <b>int</b></p>

<p><i>val lazy_tag</i> : <b>int</b></p>

<p><i>val closure_tag</i> : <b>int</b></p>

<p><i>val object_tag</i> : <b>int</b></p>

<p><i>val infix_tag</i> : <b>int</b></p>

<p><i>val forward_tag</i> : <b>int</b></p>

<p><i>val no_scan_tag</i> : <b>int</b></p>

<p><i>val abstract_tag</i> : <b>int</b></p>

<p><i>val string_tag</i> : <b>int</b></p>

<p><i>val double_tag</i> : <b>int</b></p>

<p><i>val double_array_tag</i> : <b>int</b></p>

<p><i>val custom_tag</i> : <b>int</b></p>

<p><i>val int_tag</i> : <b>int</b></p>

<p><i>val out_of_heap_tag</i> : <b>int</b></p>

<p><i>val unaligned_tag</i> : <b>int</b></p>

<p><i>module Extension_constructor :</i> <b>sig end</b></p>

<p><i>module Ephemeron :</i> <b>sig end</b></p>
