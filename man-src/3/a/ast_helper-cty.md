---
title: "Ast_helper.Cty(3)"
name: "ast_helper-cty"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-cty/"
description: "Ast_helper.Cty – Class type expressions"
---

<p>Ast_helper.Cty – Class type expressions</p> <h2>Module</h2>
<p>Module Ast_helper.Cty</p> <h2>Documentation</h2>
<p>Module <b>Cty</b> <br/> : <b>sig end</b></p>

<p>Class type expressions</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.class_type_desc -&gt; Parsetree.class_type</b></p>

<p><i>val attr</i> : <b>Parsetree.class_type -&gt; Parsetree.attribute -&gt; Parsetree.class_type</b></p>

<p><i>val constr</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.lid -&gt; Parsetree.core_type list -&gt; Parsetree.class_type</b></p>

<p><i>val signature</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.class_signature -&gt; Parsetree.class_type</b></p>

<p><i>val arrow</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Asttypes.arg_label -&gt;</b> <b>Parsetree.core_type -&gt; Parsetree.class_type -&gt; Parsetree.class_type</b></p>

<p><i>val extension</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.extension -&gt; Parsetree.class_type</b></p>

<p><i>val open_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.open_description -&gt; Parsetree.class_type -&gt; Parsetree.class_type</b></p>
