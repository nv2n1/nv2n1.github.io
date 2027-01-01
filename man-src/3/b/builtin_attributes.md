---
title: "Builtin_attributes(3)"
name: "builtin_attributes"
section: "3"
letter: "b"
url: "/docs/linux/man/3-builtin_attributes/"
description: "Builtin_attributes – Support for the builtin attributes:"
---

<p>Builtin_attributes – Support for the builtin attributes:</p> <h2>Module</h2>
<p>Module Builtin_attributes</p> <h2>Documentation</h2>
<p>Module <b>Builtin_attributes</b> <br/> : <b>sig end</b></p>

<p>Support for the builtin attributes:</p>

<p>-ocaml.alert</p>
<p>-ocaml.boxed</p>
<p>-ocaml.deprecated</p>
<p>-ocaml.deprecated_mutable</p>
<p>-ocaml.explicit_arity</p>
<p>-ocaml.immediate</p>
<p>-ocaml.immediate64</p>
<p>-ocaml.inline</p>
<p>-ocaml.inlined</p>
<p>-ocaml.noalloc</p>
<p>-ocaml.poll</p>
<p>-ocaml.ppwarning</p>
<p>-ocaml.specialise</p>
<p>-ocaml.specialised</p>
<p>-ocaml.tailcall</p>
<p>-ocaml.tail_mod_cons</p>
<p>-ocaml.unboxed</p>
<p>-ocaml.untagged</p>
<p>-ocaml.unrolled</p>
<p>-ocaml.warnerror</p>
<p>-ocaml.warning</p>
<p>-ocaml.warn_on_literal_pattern</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

 <h3>Attribute tracking for warning 53</h3>
<p><i>type current_phase</i> = <br/> | Parser <br/> | Invariant_check</p>

<p><b>register_attr</b> must be called on the locations of all attributes that should be tracked for the purpose of misplaced attribute warnings. In particular, it should be called on all attributes that are present in the source program except those that are contained in the payload of another attribute (because these may be left behind by a ppx and intentionally ignored by the compiler).</p>
<p>The <b>current_phase</b> argument indicates when this function is being called</p>
<p>-either when an attribute is created in the parser or when we see an attribute while running the check in the <b>Ast_invariants</b> module. This is used to ensure that we track only attributes from the final version of the parse tree: we skip adding attributes seen at parse time if we can see that a ppx will be run later, because the <b>Ast_invariants</b> check is always run on the result of a ppx.</p>
<p>Note that the <b>Ast_invariants</b> check is also run on parse trees created from marshalled ast files if no ppx is being used, ensuring we don't miss attributes in that case.</p>

<p><i>val register_attr</i> : <b>current_phase -&gt; string Location.loc -&gt; unit</b></p>

<p><i>val mark_payload_attrs_used</i> : <b>Parsetree.payload -&gt; unit</b></p>
<p>Marks the attributes hiding in the payload of another attribute used, for the purposes of misplaced attribute warnings (see comment on <b>current_phase</b> above). In the parser, it's simplest to add these to the table and remove them later, rather than threading through state tracking whether we're in an attribute payload.</p>

<p><i>val warn_unused</i> : <b>unit -&gt; unit</b></p>
<p>Issue misplaced attribute warnings for all attributes created with <b>mk_internal</b> but not yet marked used. Does nothing if compilation is stopped before lambda due to command-line flags.</p>

 <h3>Warning 53 helpers for environment attributes</h3>
<p>Some attributes, like deprecation markers, do not affect the compilation of the definition on which they appear, but rather result in warnings on future uses of that definition. This is implemented by moving the raw attributes into the environment, where they will be noticed on future accesses.</p>
<p>To make misplaced attribute warnings work appropriately for these attributes, we mark them &quot;used&quot; when they are moved into the environment. This is done with the helper functions in this section.</p>
<p><i>val mark_alert_used</i> : <b>Parsetree.attribute -&gt; unit</b></p>
<p>Marks the attribute used for the purposes of misplaced attribute warnings if it is an alert. Call this when moving things allowed to have alert attributes into the environment.</p>

<p><i>val mark_alerts_used</i> : <b>Parsetree.attributes -&gt; unit</b></p>
<p>The same as <b>List.iter mark_alert_used</b> .</p>

<p><i>val mark_warn_on_literal_pattern_used</i> : <b>Parsetree.attributes -&gt; unit</b></p>
<p>Marks &quot;warn_on_literal_pattern&quot; attributes used for the purposes of misplaced attribute warnings. Call this when moving constructors into the environment.</p>

<p><i>val mark_deprecated_mutable_used</i> : <b>Parsetree.attributes -&gt; unit</b></p>
<p>Marks &quot;deprecated_mutable&quot; attributes used for the purposes of misplaced attribute warnings. Call this when moving labels of mutable fields into the environment.</p>

 <h3>Helpers for alert and warning attributes</h3>
<p><i>val check_alerts</i> : <b>Location.t -&gt; Parsetree.attributes -&gt; string -&gt; unit</b></p>

<p><i>val check_alerts_inclusion</i> : <b>def:Location.t -&gt;</b> <b>use:Location.t -&gt;</b> <b>Location.t -&gt; Parsetree.attributes -&gt; Parsetree.attributes -&gt; string -&gt; unit</b></p>

<p><i>val alerts_of_attrs</i> : <b>Parsetree.attributes -&gt; Misc.alerts</b></p>

<p><i>val alerts_of_sig</i> : <b>mark:bool -&gt; Parsetree.signature -&gt; Misc.alerts</b></p>

<p><i>val alerts_of_str</i> : <b>mark:bool -&gt; Parsetree.structure -&gt; Misc.alerts</b></p>

<p><i>val check_deprecated_mutable</i> : <b>Location.t -&gt; Parsetree.attributes -&gt; string -&gt; unit</b></p>

<p><i>val check_deprecated_mutable_inclusion</i> : <b>def:Location.t -&gt;</b> <b>use:Location.t -&gt;</b> <b>Location.t -&gt; Parsetree.attributes -&gt; Parsetree.attributes -&gt; string -&gt; unit</b></p>

<p><i>val error_of_extension</i> : <b>Parsetree.extension -&gt; Location.error</b></p>

<p><i>val warning_attribute</i> : <b>?ppwarning:bool -&gt; Parsetree.attribute -&gt; unit</b></p>
<p>Apply warning settings from the specified attribute. &quot;ocaml.warning&quot;/&quot;ocaml.warnerror&quot; (and variants without the prefix) are processed and marked used for warning 53. Other attributes are ignored.</p>
<p>Also implement ocaml.ppwarning (unless ~ppwarning:false is passed).</p>

<p><i>val warning_scope</i> : <b>?ppwarning:bool -&gt; Parsetree.attributes -&gt; (unit -&gt; 'a) -&gt; 'a</b></p>
<p>Execute a function in a new scope for warning settings. This means that the effect of any call to <b>warning_attribute</b> during the execution of this function will be discarded after execution.</p>
<p>The function also takes a list of attributes which are processed with <b>warning_attribute</b> in the fresh scope before the function is executed.</p>

 <h3>Helpers for searching for particular attributes</h3>
<p><i>val has_attribute</i> : <b>string -&gt; Parsetree.attributes -&gt; bool</b></p>

<p><b>has_attribute name attrs</b> is true if an attribute with name <b>name</b> or <b>&quot;ocaml.&quot; ^ name</b> is present in <b>attrs</b> . It marks that attribute used for the purposes of misplaced attribute warnings.</p>

<p><i>type attr_action</i> = <br/> | Mark_used_only <br/> | Return</p>

<p><b>select_attributes actions attrs</b> finds the elements of <b>attrs</b> that appear in <b>actions</b> and either returns them or just marks them used, according to the corresponding <b>attr_action</b> .</p>
<p>Each element <b>(nm, action)</b> of the <b>actions</b> list is an attribute along with an <b>attr_action</b> specifying what to do with that attribute. The action is used to accommodate different compiler configurations. If an attribute is used only in some compiler configurations, it's important that we still look for it and mark it used when compiling with other configurations. Otherwise, we would issue spurious misplaced attribute warnings.</p>

<p><i>val select_attributes</i> : <b>(string * attr_action) list -&gt;</b> <b>Parsetree.attributes -&gt; Parsetree.attributes</b></p>

<p><i>val attr_equals_builtin</i> : <b>Parsetree.attribute -&gt; string -&gt; bool</b></p>

<p><b>attr_equals_builtin attr s</b> is true if the name of the attribute is <b>s</b> or <b>&quot;ocaml.&quot; ^ s</b> . This is useful for manually inspecting attribute names, but note that doing so will not result in marking the attribute used for the purpose of warning 53, so it is usually preferable to use <b>has_attribute</b> or <b>select_attributes</b> .</p>

<p><i>val warn_on_literal_pattern</i> : <b>Parsetree.attributes -&gt; bool</b></p>

<p><i>val explicit_arity</i> : <b>Parsetree.attributes -&gt; bool</b></p>

<p><i>val immediate</i> : <b>Parsetree.attributes -&gt; bool</b></p>

<p><i>val immediate64</i> : <b>Parsetree.attributes -&gt; bool</b></p>

<p><i>val has_unboxed</i> : <b>Parsetree.attributes -&gt; bool</b></p>

<p><i>val has_boxed</i> : <b>Parsetree.attributes -&gt; bool</b></p>

<p><i>val has_atomic</i> : <b>Parsetree.attributes -&gt; bool</b></p>
