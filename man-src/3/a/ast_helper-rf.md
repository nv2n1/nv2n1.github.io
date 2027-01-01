---
title: "Ast_helper.Rf(3)"
name: "ast_helper-rf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-rf/"
description: "Ast_helper.Rf – Row fields"
---

<p>Ast_helper.Rf – Row fields</p> <h2>Module</h2>
<p>Module Ast_helper.Rf</p> <h2>Documentation</h2>
<p>Module <b>Rf</b> <br/> : <b>sig end</b></p>

<p>Row fields</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.row_field_desc -&gt; Parsetree.row_field</b></p>

<p><i>val tag</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Asttypes.label Ast_helper.with_loc -&gt;</b> <b>bool -&gt; Parsetree.core_type list -&gt; Parsetree.row_field</b></p>

<p><i>val inherit_</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.core_type -&gt; Parsetree.row_field</b></p>
