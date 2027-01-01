---
title: "Ast_helper.Te(3)"
name: "ast_helper-te"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-te/"
description: "Ast_helper.Te – Type extensions"
---

<p>Ast_helper.Te – Type extensions</p> <h2>Module</h2>
<p>Module Ast_helper.Te</p> <h2>Documentation</h2>
<p>Module <b>Te</b> <br/> : <b>sig end</b></p>

<p>Type extensions</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>?docs:Docstrings.docs -&gt;</b> <b>?params:(Parsetree.core_type * (Asttypes.variance * Asttypes.injectivity))</b> <b>list -&gt;</b> <b>?priv:Asttypes.private_flag -&gt;</b> <b>Ast_helper.lid -&gt;</b> <b>Parsetree.extension_constructor list -&gt; Parsetree.type_extension</b></p>

<p><i>val mk_exception</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>?docs:Docstrings.docs -&gt;</b> <b>Parsetree.extension_constructor -&gt; Parsetree.type_exception</b></p>

<p><i>val constructor</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>?docs:Docstrings.docs -&gt;</b> <b>?info:Docstrings.info -&gt;</b> <b>Ast_helper.str -&gt;</b> <b>Parsetree.extension_constructor_kind -&gt; Parsetree.extension_constructor</b></p>

<p><i>val decl</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>?docs:Docstrings.docs -&gt;</b> <b>?info:Docstrings.info -&gt;</b> <b>?vars:Ast_helper.str list -&gt;</b> <b>?args:Parsetree.constructor_arguments -&gt;</b> <b>?res:Parsetree.core_type -&gt; Ast_helper.str -&gt; Parsetree.extension_constructor</b></p>

<p><i>val rebind</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>?docs:Docstrings.docs -&gt;</b> <b>?info:Docstrings.info -&gt;</b> <b>Ast_helper.str -&gt; Ast_helper.lid -&gt; Parsetree.extension_constructor</b></p>
