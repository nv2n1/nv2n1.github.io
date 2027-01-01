---
title: "Ast_helper.Pat(3)"
name: "ast_helper-pat"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-pat/"
description: "Ast_helper.Pat – Patterns"
---

<p>Ast_helper.Pat – Patterns</p> <h2>Module</h2>
<p>Module Ast_helper.Pat</p> <h2>Documentation</h2>
<p>Module <b>Pat</b> <br/> : <b>sig end</b></p>

<p>Patterns</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.pattern_desc -&gt; Parsetree.pattern</b></p>

<p><i>val attr</i> : <b>Parsetree.pattern -&gt; Parsetree.attribute -&gt; Parsetree.pattern</b></p>

<p><i>val any</i> : <b>?loc:Ast_helper.loc -&gt; ?attrs:Ast_helper.attrs -&gt; unit -&gt; Parsetree.pattern</b></p>

<p><i>val var</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Ast_helper.str -&gt; Parsetree.pattern</b></p>

<p><i>val alias</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.pattern -&gt; Ast_helper.str -&gt; Parsetree.pattern</b></p>

<p><i>val constant</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.constant -&gt; Parsetree.pattern</b></p>

<p><i>val interval</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.constant -&gt; Parsetree.constant -&gt; Parsetree.pattern</b></p>

<p><i>val tuple</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>(string option * Parsetree.pattern) list -&gt;</b> <b>Asttypes.closed_flag -&gt; Parsetree.pattern</b></p>

<p><i>val construct</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.lid -&gt;</b> <b>(Ast_helper.str list * Parsetree.pattern) option -&gt; Parsetree.pattern</b></p>

<p><i>val variant</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Asttypes.label -&gt; Parsetree.pattern option -&gt; Parsetree.pattern</b></p>

<p><i>val record</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>(Ast_helper.lid * Parsetree.pattern) list -&gt;</b> <b>Asttypes.closed_flag -&gt; Parsetree.pattern</b></p>

<p><i>val array</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.pattern list -&gt; Parsetree.pattern</b></p>

<p><i>val or_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.pattern -&gt; Parsetree.pattern -&gt; Parsetree.pattern</b></p>

<p><i>val constraint_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.pattern -&gt; Parsetree.core_type -&gt; Parsetree.pattern</b></p>

<p><i>val type_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Ast_helper.lid -&gt; Parsetree.pattern</b></p>

<p><i>val lazy_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.pattern -&gt; Parsetree.pattern</b></p>

<p><i>val unpack</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Ast_helper.str_opt -&gt; Parsetree.pattern</b></p>

<p><i>val open_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.lid -&gt; Parsetree.pattern -&gt; Parsetree.pattern</b></p>

<p><i>val exception_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.pattern -&gt; Parsetree.pattern</b></p>

<p><i>val effect_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.pattern -&gt; Parsetree.pattern -&gt; Parsetree.pattern</b></p>

<p><i>val extension</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.extension -&gt; Parsetree.pattern</b></p>
