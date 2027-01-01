---
title: "Ast_helper.Cf(3)"
name: "ast_helper-cf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-cf/"
description: "Ast_helper.Cf – Class fields"
---

<p>Ast_helper.Cf – Class fields</p> <h2>Module</h2>
<p>Module Ast_helper.Cf</p> <h2>Documentation</h2>
<p>Module <b>Cf</b> <br/> : <b>sig end</b></p>

<p>Class fields</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>?docs:Docstrings.docs -&gt; Parsetree.class_field_desc -&gt; Parsetree.class_field</b></p>

<p><i>val attr</i> : <b>Parsetree.class_field -&gt; Parsetree.attribute -&gt; Parsetree.class_field</b></p>

<p><i>val inherit_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Asttypes.override_flag -&gt;</b> <b>Parsetree.class_expr -&gt; Ast_helper.str option -&gt; Parsetree.class_field</b></p>

<p><i>val val_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.str -&gt;</b> <b>Asttypes.mutable_flag -&gt; Parsetree.class_field_kind -&gt; Parsetree.class_field</b></p>

<p><i>val method_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.str -&gt;</b> <b>Asttypes.private_flag -&gt; Parsetree.class_field_kind -&gt; Parsetree.class_field</b></p>

<p><i>val constraint_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.core_type -&gt; Parsetree.core_type -&gt; Parsetree.class_field</b></p>

<p><i>val initializer_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.expression -&gt; Parsetree.class_field</b></p>

<p><i>val extension</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.extension -&gt; Parsetree.class_field</b></p>

<p><i>val attribute</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.attribute -&gt; Parsetree.class_field</b></p>

<p><i>val text</i> : <b>Docstrings.text -&gt; Parsetree.class_field list</b></p>

<p><i>val virtual_</i> : <b>Parsetree.core_type -&gt; Parsetree.class_field_kind</b></p>

<p><i>val concrete</i> : <b>Asttypes.override_flag -&gt; Parsetree.expression -&gt; Parsetree.class_field_kind</b></p>
