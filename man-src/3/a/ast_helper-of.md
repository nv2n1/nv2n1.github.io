---
title: "Ast_helper.Of(3)"
name: "ast_helper-of"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-of/"
description: "Ast_helper.Of – Object fields"
---

<p>Ast_helper.Of – Object fields</p> <h2>Module</h2>
<p>Module Ast_helper.Of</p> <h2>Documentation</h2>
<p>Module <b>Of</b> <br/> : <b>sig end</b></p>

<p>Object fields</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.object_field_desc -&gt; Parsetree.object_field</b></p>

<p><i>val tag</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Asttypes.label Ast_helper.with_loc -&gt;</b> <b>Parsetree.core_type -&gt; Parsetree.object_field</b></p>

<p><i>val inherit_</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.core_type -&gt; Parsetree.object_field</b></p>
