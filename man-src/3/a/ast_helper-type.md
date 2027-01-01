---
title: "Ast_helper.Type(3)"
name: "ast_helper-type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-type/"
description: "Ast_helper.Type – Type declarations"
---

<p>Ast_helper.Type – Type declarations</p> <h2>Module</h2>
<p>Module Ast_helper.Type</p> <h2>Documentation</h2>
<p>Module <b>Type</b> <br/> : <b>sig end</b></p>

<p>Type declarations</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>?docs:Docstrings.docs -&gt;</b> <b>?text:Docstrings.text -&gt;</b> <b>?params:(Parsetree.core_type * (Asttypes.variance * Asttypes.injectivity))</b> <b>list -&gt;</b> <b>?cstrs:(Parsetree.core_type * Parsetree.core_type * Ast_helper.loc) list -&gt;</b> <b>?kind:Parsetree.type_kind -&gt;</b> <b>?priv:Asttypes.private_flag -&gt;</b> <b>?manifest:Parsetree.core_type -&gt; Ast_helper.str -&gt; Parsetree.type_declaration</b></p>

<p><i>val constructor</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>?info:Docstrings.info -&gt;</b> <b>?vars:Ast_helper.str list -&gt;</b> <b>?args:Parsetree.constructor_arguments -&gt;</b> <b>?res:Parsetree.core_type -&gt;</b> <b>Ast_helper.str -&gt; Parsetree.constructor_declaration</b></p>

<p><i>val field</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>?info:Docstrings.info -&gt;</b> <b>?mut:Asttypes.mutable_flag -&gt;</b> <b>Ast_helper.str -&gt; Parsetree.core_type -&gt; Parsetree.label_declaration</b></p>
