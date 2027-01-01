---
title: "Ast_helper.Cl(3)"
name: "ast_helper-cl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-cl/"
description: "Ast_helper.Cl – Class expressions"
---

<p>Ast_helper.Cl – Class expressions</p> <h2>Module</h2>
<p>Module Ast_helper.Cl</p> <h2>Documentation</h2>
<p>Module <b>Cl</b> <br/> : <b>sig end</b></p>

<p>Class expressions</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.class_expr_desc -&gt; Parsetree.class_expr</b></p>

<p><i>val attr</i> : <b>Parsetree.class_expr -&gt; Parsetree.attribute -&gt; Parsetree.class_expr</b></p>

<p><i>val constr</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.lid -&gt; Parsetree.core_type list -&gt; Parsetree.class_expr</b></p>

<p><i>val structure</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.class_structure -&gt; Parsetree.class_expr</b></p>

<p><i>val fun_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Asttypes.arg_label -&gt;</b> <b>Parsetree.expression option -&gt;</b> <b>Parsetree.pattern -&gt; Parsetree.class_expr -&gt; Parsetree.class_expr</b></p>

<p><i>val apply</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.class_expr -&gt;</b> <b>(Asttypes.arg_label * Parsetree.expression) list -&gt; Parsetree.class_expr</b></p>

<p><i>val let_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Asttypes.rec_flag -&gt;</b> <b>Parsetree.value_binding list -&gt; Parsetree.class_expr -&gt; Parsetree.class_expr</b></p>

<p><i>val constraint_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.class_expr -&gt; Parsetree.class_type -&gt; Parsetree.class_expr</b></p>

<p><i>val extension</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.extension -&gt; Parsetree.class_expr</b></p>

<p><i>val open_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.open_description -&gt; Parsetree.class_expr -&gt; Parsetree.class_expr</b></p>
