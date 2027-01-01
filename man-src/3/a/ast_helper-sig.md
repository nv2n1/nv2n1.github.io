---
title: "Ast_helper.Sig(3)"
name: "ast_helper-sig"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-sig/"
description: "Ast_helper.Sig – Signature items"
---

<p>Ast_helper.Sig – Signature items</p> <h2>Module</h2>
<p>Module Ast_helper.Sig</p> <h2>Documentation</h2>
<p>Module <b>Sig</b> <br/> : <b>sig end</b></p>

<p>Signature items</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.signature_item_desc -&gt; Parsetree.signature_item</b></p>

<p><i>val value</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.value_description -&gt; Parsetree.signature_item</b></p>

<p><i>val type_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Asttypes.rec_flag -&gt;</b> <b>Parsetree.type_declaration list -&gt; Parsetree.signature_item</b></p>

<p><i>val type_subst</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.type_declaration list -&gt; Parsetree.signature_item</b></p>

<p><i>val type_extension</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.type_extension -&gt; Parsetree.signature_item</b></p>

<p><i>val exception_</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.type_exception -&gt; Parsetree.signature_item</b></p>

<p><i>val module_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.module_declaration -&gt; Parsetree.signature_item</b></p>

<p><i>val mod_subst</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.module_substitution -&gt; Parsetree.signature_item</b></p>

<p><i>val rec_module</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.module_declaration list -&gt; Parsetree.signature_item</b></p>

<p><i>val modtype</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.module_type_declaration -&gt; Parsetree.signature_item</b></p>

<p><i>val modtype_subst</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.module_type_declaration -&gt; Parsetree.signature_item</b></p>

<p><i>val open_</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.open_description -&gt; Parsetree.signature_item</b></p>

<p><i>val include_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.include_description -&gt; Parsetree.signature_item</b></p>

<p><i>val class_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.class_description list -&gt; Parsetree.signature_item</b></p>

<p><i>val class_type</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.class_type_declaration list -&gt; Parsetree.signature_item</b></p>

<p><i>val extension</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.extension -&gt; Parsetree.signature_item</b></p>

<p><i>val attribute</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.attribute -&gt; Parsetree.signature_item</b></p>

<p><i>val text</i> : <b>Docstrings.text -&gt; Parsetree.signature_item list</b></p>
