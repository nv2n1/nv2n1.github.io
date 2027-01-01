---
title: "Ast_helper.Str(3)"
name: "ast_helper-str"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-str/"
description: "Ast_helper.Str – Structure items"
---

<p>Ast_helper.Str – Structure items</p> <h2>Module</h2>
<p>Module Ast_helper.Str</p> <h2>Documentation</h2>
<p>Module <b>Str</b> <br/> : <b>sig end</b></p>

<p>Structure items</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.structure_item_desc -&gt; Parsetree.structure_item</b></p>

<p><i>val eval</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Parsetree.attributes -&gt;</b> <b>Parsetree.expression -&gt; Parsetree.structure_item</b></p>

<p><i>val value</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Asttypes.rec_flag -&gt; Parsetree.value_binding list -&gt; Parsetree.structure_item</b></p>

<p><i>val primitive</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.value_description -&gt; Parsetree.structure_item</b></p>

<p><i>val type_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Asttypes.rec_flag -&gt;</b> <b>Parsetree.type_declaration list -&gt; Parsetree.structure_item</b></p>

<p><i>val type_extension</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.type_extension -&gt; Parsetree.structure_item</b></p>

<p><i>val exception_</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.type_exception -&gt; Parsetree.structure_item</b></p>

<p><i>val module_</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.module_binding -&gt; Parsetree.structure_item</b></p>

<p><i>val rec_module</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.module_binding list -&gt; Parsetree.structure_item</b></p>

<p><i>val modtype</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.module_type_declaration -&gt; Parsetree.structure_item</b></p>

<p><i>val open_</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.open_declaration -&gt; Parsetree.structure_item</b></p>

<p><i>val class_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.class_declaration list -&gt; Parsetree.structure_item</b></p>

<p><i>val class_type</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.class_type_declaration list -&gt; Parsetree.structure_item</b></p>

<p><i>val include_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>Parsetree.include_declaration -&gt; Parsetree.structure_item</b></p>

<p><i>val extension</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.extension -&gt; Parsetree.structure_item</b></p>

<p><i>val attribute</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.attribute -&gt; Parsetree.structure_item</b></p>

<p><i>val text</i> : <b>Docstrings.text -&gt; Parsetree.structure_item list</b></p>
