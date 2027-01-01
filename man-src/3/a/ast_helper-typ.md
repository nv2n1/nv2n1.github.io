---
title: "Ast_helper.Typ(3)"
name: "ast_helper-typ"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-typ/"
description: "Ast_helper.Typ – Type expressions"
---

<p>Ast_helper.Typ – Type expressions</p> <h2>Module</h2>
<p>Module Ast_helper.Typ</p> <h2>Documentation</h2>
<p>Module <b>Typ</b> <br/> : <b>sig end</b></p>

<p>Type expressions</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.core_type_desc -&gt; Parsetree.core_type</b></p>

<p><i>val attr</i> : <b>Parsetree.core_type -&gt; Parsetree.attribute -&gt; Parsetree.core_type</b></p>

<p><i>val any</i> : <b>?loc:Ast_helper.loc -&gt; ?attrs:Ast_helper.attrs -&gt; unit -&gt; Parsetree.core_type</b></p>

<p><i>val var</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; string -&gt; Parsetree.core_type</b></p>

<p><i>val arrow</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Asttypes.arg_label -&gt;</b> <b>Parsetree.core_type -&gt; Parsetree.core_type -&gt; Parsetree.core_type</b></p>

<p><i>val tuple</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>(string option * Parsetree.core_type) list -&gt; Parsetree.core_type</b></p>

<p><i>val constr</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.lid -&gt; Parsetree.core_type list -&gt; Parsetree.core_type</b></p>

<p><i>val object_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.object_field list -&gt; Asttypes.closed_flag -&gt; Parsetree.core_type</b></p>

<p><i>val class_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.lid -&gt; Parsetree.core_type list -&gt; Parsetree.core_type</b></p>

<p><i>val alias</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.core_type -&gt; string Ast_helper.with_loc -&gt; Parsetree.core_type</b></p>

<p><i>val variant</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.row_field list -&gt;</b> <b>Asttypes.closed_flag -&gt; Asttypes.label list option -&gt; Parsetree.core_type</b></p>

<p><i>val poly</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.str list -&gt; Parsetree.core_type -&gt; Parsetree.core_type</b></p>

<p><i>val package</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.package_type -&gt; Parsetree.core_type</b></p>

<p><i>val open_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.lid -&gt; Parsetree.core_type -&gt; Parsetree.core_type</b></p>

<p><i>val extension</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.extension -&gt; Parsetree.core_type</b></p>

<p><i>val force_poly</i> : <b>Parsetree.core_type -&gt; Parsetree.core_type</b></p>

<p><i>val varify_constructors</i> : <b>Ast_helper.str list -&gt; Parsetree.core_type -&gt; Parsetree.core_type</b></p>

<p><b>varify_constructors newtypes te</b> is type expression <b>te</b> , of which any of nullary type constructor <b>tc</b> is replaced by type variable of the same name, if <b>tc</b> 's name appears in <b>newtypes</b> . Raise <b>Syntaxerr.Variable_in_scope</b> if any type variable inside <b>te</b> appears in <b>newtypes</b> .</p>

<p><b>Since</b> 4.05</p>

<p><i>val package_type</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.lid -&gt;</b> <b>(Ast_helper.lid * Parsetree.core_type) list -&gt; Parsetree.package_type</b></p>
<p><b>Since</b> 5.4</p>
