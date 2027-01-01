---
title: "Ast_helper.Ctf(3)"
name: "ast_helper-ctf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-ctf/"
description: "Ast_helper.Ctf – Class type fields"
---

<p>Ast_helper.Ctf – Class type fields</p> <h2>Module</h2>
<p>Module Ast_helper.Ctf</p> <h2>Documentation</h2>
<p>Module <b>Ctf</b> <br/> : <b>sig end</b></p>

<p>Class type fields</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>?docs:Docstrings.docs -&gt;</b> <b>Parsetree.class_type_field_desc -&gt; Parsetree.class_type_field</b></p>

<p><i>val attr</i> : <b>Parsetree.class_type_field -&gt;</b> <b>Parsetree.attribute -&gt; Parsetree.class_type_field</b></p>

<p><i>val inherit_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.class_type -&gt; Parsetree.class_type_field</b></p>

<p><i>val val_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.str -&gt;</b> <b>Asttypes.mutable_flag -&gt;</b> <b>Asttypes.virtual_flag -&gt; Parsetree.core_type -&gt; Parsetree.class_type_field</b></p>

<p><i>val method_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.str -&gt;</b> <b>Asttypes.private_flag -&gt;</b> <b>Asttypes.virtual_flag -&gt; Parsetree.core_type -&gt; Parsetree.class_type_field</b></p>

<p><i>val constraint_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.core_type -&gt; Parsetree.core_type -&gt; Parsetree.class_type_field</b></p>

<p><i>val extension</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.extension -&gt; Parsetree.class_type_field</b></p>

<p><i>val attribute</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.attribute -&gt; Parsetree.class_type_field</b></p>

<p><i>val text</i> : <b>Docstrings.text -&gt; Parsetree.class_type_field list</b></p>
