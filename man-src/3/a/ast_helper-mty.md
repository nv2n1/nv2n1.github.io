---
title: "Ast_helper.Mty(3)"
name: "ast_helper-mty"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-mty/"
description: "Ast_helper.Mty – Module type expressions"
---

<p>Ast_helper.Mty – Module type expressions</p> <h2>Module</h2>
<p>Module Ast_helper.Mty</p> <h2>Documentation</h2>
<p>Module <b>Mty</b> <br/> : <b>sig end</b></p>

<p>Module type expressions</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.module_type_desc -&gt; Parsetree.module_type</b></p>

<p><i>val attr</i> : <b>Parsetree.module_type -&gt; Parsetree.attribute -&gt; Parsetree.module_type</b></p>

<p><i>val ident</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Ast_helper.lid -&gt; Parsetree.module_type</b></p>

<p><i>val alias</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Ast_helper.lid -&gt; Parsetree.module_type</b></p>

<p><i>val signature</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.signature -&gt; Parsetree.module_type</b></p>

<p><i>val functor_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.functor_parameter -&gt; Parsetree.module_type -&gt; Parsetree.module_type</b></p>

<p><i>val with_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.module_type -&gt;</b> <b>Parsetree.with_constraint list -&gt; Parsetree.module_type</b></p>

<p><i>val typeof_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.module_expr -&gt; Parsetree.module_type</b></p>

<p><i>val extension</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.extension -&gt; Parsetree.module_type</b></p>
