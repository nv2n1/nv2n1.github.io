---
title: "Pprintast(3)"
name: "pprintast"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pprintast/"
description: "Pprintast – Pretty-printers for Parsetree"
---

<p>Pprintast – Pretty-printers for Parsetree</p> <h2>Module</h2>
<p>Module Pprintast</p> <h2>Documentation</h2>
<p>Module <b>Pprintast</b> <br/> : <b>sig end</b></p>

<p>Pretty-printers for <b>Parsetree</b></p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>type space_formatter</i> = <b>(unit, Format.formatter, unit) format</b></p>

<p><i>val longident</i> : <b>Format.formatter -&gt; Longident.t -&gt; unit</b></p>

<p><i>val constr</i> : <b>Format.formatter -&gt; Longident.t -&gt; unit</b></p>

<p><i>val expression</i> : <b>Format.formatter -&gt; Parsetree.expression -&gt; unit</b></p>

<p><i>val string_of_expression</i> : <b>Parsetree.expression -&gt; string</b></p>

<p><i>val pattern</i> : <b>Format.formatter -&gt; Parsetree.pattern -&gt; unit</b></p>

<p><i>val core_type</i> : <b>Format.formatter -&gt; Parsetree.core_type -&gt; unit</b></p>

<p><i>val signature</i> : <b>Format.formatter -&gt; Parsetree.signature -&gt; unit</b></p>

<p><i>val structure</i> : <b>Format.formatter -&gt; Parsetree.structure -&gt; unit</b></p>

<p><i>val string_of_structure</i> : <b>Parsetree.structure -&gt; string</b></p>

<p><i>val module_expr</i> : <b>Format.formatter -&gt; Parsetree.module_expr -&gt; unit</b></p>

<p><i>val toplevel_phrase</i> : <b>Format.formatter -&gt; Parsetree.toplevel_phrase -&gt; unit</b></p>

<p><i>val top_phrase</i> : <b>Format.formatter -&gt; Parsetree.toplevel_phrase -&gt; unit</b></p>

<p><i>val class_field</i> : <b>Format.formatter -&gt; Parsetree.class_field -&gt; unit</b></p>

<p><i>val class_type_field</i> : <b>Format.formatter -&gt; Parsetree.class_type_field -&gt; unit</b></p>

<p><i>val class_expr</i> : <b>Format.formatter -&gt; Parsetree.class_expr -&gt; unit</b></p>

<p><i>val class_type</i> : <b>Format.formatter -&gt; Parsetree.class_type -&gt; unit</b></p>

<p><i>val module_type</i> : <b>Format.formatter -&gt; Parsetree.module_type -&gt; unit</b></p>

<p><i>val structure_item</i> : <b>Format.formatter -&gt; Parsetree.structure_item -&gt; unit</b></p>

<p><i>val signature_item</i> : <b>Format.formatter -&gt; Parsetree.signature_item -&gt; unit</b></p>

<p><i>val binding</i> : <b>Format.formatter -&gt; Parsetree.value_binding -&gt; unit</b></p>

<p><i>val payload</i> : <b>Format.formatter -&gt; Parsetree.payload -&gt; unit</b></p>

<p><i>val tyvar_of_name</i> : <b>string -&gt; string</b></p>
<p>Turn a type variable name into a valid identifier, taking care of the special treatment required for the single quote character in second position, or for keywords by escaping them with \#. No-op on &quot;_&quot;.</p>

<p><i>val tyvar</i> : <b>Format.formatter -&gt; string -&gt; unit</b></p>
<p>Print a type variable name as a valid identifier, taking care of the special treatment required for the single quote character in second position, or for keywords by escaping them with \#. No-op on &quot;_&quot;.</p>

<p><i>module Doc :</i> <b>sig end</b></p>

<p><b>Format_doc</b> functions for error messages</p>
