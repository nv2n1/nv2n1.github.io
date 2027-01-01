---
title: "Depend(3)"
name: "depend"
section: "3"
letter: "d"
url: "/docs/linux/man/3-depend/"
description: "Depend – Module dependencies."
---

<p>Depend – Module dependencies.</p> <h2>Module</h2>
<p>Module Depend</p> <h2>Documentation</h2>
<p>Module <b>Depend</b> <br/> : <b>sig end</b></p>

<p>Module dependencies.</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>module String :</i> <b>(module Misc.Stdlib.String)</b></p>

<p><i>type map_tree</i> = <br/> | Node <b>of</b> <b>String.Set.t * bound_map</b></p>

<p><i>type bound_map</i> = <b>map_tree String.Map.t</b></p>

<p><i>val make_leaf</i> : <b>string -&gt; map_tree</b></p>

<p><i>val make_node</i> : <b>bound_map -&gt; map_tree</b></p>

<p><i>val weaken_map</i> : <b>String.Set.t -&gt; map_tree -&gt; map_tree</b></p>

<p><i>val free_structure_names</i> : <b>String.Set.t ref</b></p>
<p>Collect free module identifiers in the a.s.t.</p>

<p><i>val pp_deps</i> : <b>string list ref</b></p>
<p>Dependencies found by preprocessing tools.</p>

<p><i>val open_module</i> : <b>bound_map -&gt; Longident.t -&gt; bound_map</b></p>

<p><i>val add_use_file</i> : <b>bound_map -&gt; Parsetree.toplevel_phrase list -&gt; unit</b></p>

<p><i>val add_signature</i> : <b>bound_map -&gt; Parsetree.signature -&gt; unit</b></p>

<p><i>val add_implementation</i> : <b>bound_map -&gt; Parsetree.structure -&gt; unit</b></p>

<p><i>val add_implementation_binding</i> : <b>bound_map -&gt; Parsetree.structure -&gt; bound_map</b></p>

<p><i>val add_signature_binding</i> : <b>bound_map -&gt; Parsetree.signature -&gt; bound_map</b></p>
