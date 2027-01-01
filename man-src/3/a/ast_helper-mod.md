---
title: "Ast_helper.Mod(3)"
name: "ast_helper-mod"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-mod/"
description: "Ast_helper.Mod – Module expressions"
---

<p>Ast_helper.Mod – Module expressions</p> <h2>Module</h2>
<p>Module Ast_helper.Mod</p> <h2>Documentation</h2>
<p>Module <b>Mod</b> <br/> : <b>sig end</b></p>

<p>Module expressions</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.module_expr_desc -&gt; Parsetree.module_expr</b></p>

<p><i>val attr</i> : <b>Parsetree.module_expr -&gt; Parsetree.attribute -&gt; Parsetree.module_expr</b></p>

<p><i>val ident</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Ast_helper.lid -&gt; Parsetree.module_expr</b></p>

<p><i>val structure</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.structure -&gt; Parsetree.module_expr</b></p>

<p><i>val functor_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.functor_parameter -&gt; Parsetree.module_expr -&gt; Parsetree.module_expr</b></p>

<p><i>val apply</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.module_expr -&gt; Parsetree.module_expr -&gt; Parsetree.module_expr</b></p>

<p><i>val apply_unit</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.module_expr -&gt; Parsetree.module_expr</b></p>

<p><i>val constraint_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.module_expr -&gt; Parsetree.module_type -&gt; Parsetree.module_expr</b></p>

<p><i>val unpack</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.expression -&gt; Parsetree.module_expr</b></p>

<p><i>val extension</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.extension -&gt; Parsetree.module_expr</b></p>
