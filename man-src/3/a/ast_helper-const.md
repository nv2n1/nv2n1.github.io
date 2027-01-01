---
title: "Ast_helper.Const(3)"
name: "ast_helper-const"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-const/"
description: "Ast_helper.Const – no description"
---

<p>Ast_helper.Const – no description</p> <h2>Module</h2>
<p>Module Ast_helper.Const</p> <h2>Documentation</h2>
<p>Module <b>Const</b> <br/> : <b>sig end</b></p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt; Parsetree.constant_desc -&gt; Parsetree.constant</b></p>

<p><i>val char</i> : <b>?loc:Ast_helper.loc -&gt; char -&gt; Parsetree.constant</b></p>

<p><i>val string</i> : <b>?quotation_delimiter:string -&gt;</b> <b>?loc:Location.t -&gt; string -&gt; Parsetree.constant</b></p>

<p><i>val integer</i> : <b>?loc:Ast_helper.loc -&gt; ?suffix:char -&gt; string -&gt; Parsetree.constant</b></p>

<p><i>val int</i> : <b>?loc:Ast_helper.loc -&gt; ?suffix:char -&gt; int -&gt; Parsetree.constant</b></p>

<p><i>val int32</i> : <b>?loc:Ast_helper.loc -&gt; ?suffix:char -&gt; int32 -&gt; Parsetree.constant</b></p>

<p><i>val int64</i> : <b>?loc:Ast_helper.loc -&gt; ?suffix:char -&gt; int64 -&gt; Parsetree.constant</b></p>

<p><i>val nativeint</i> : <b>?loc:Ast_helper.loc -&gt; ?suffix:char -&gt; nativeint -&gt; Parsetree.constant</b></p>

<p><i>val float</i> : <b>?loc:Ast_helper.loc -&gt; ?suffix:char -&gt; string -&gt; Parsetree.constant</b></p>
