---
title: "Ast_helper.Exp(3)"
name: "ast_helper-exp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ast_helper-exp/"
description: "Ast_helper.Exp – Expressions"
---

<p>Ast_helper.Exp – Expressions</p> <h2>Module</h2>
<p>Module Ast_helper.Exp</p> <h2>Documentation</h2>
<p>Module <b>Exp</b> <br/> : <b>sig end</b></p>

<p>Expressions</p>

<p><i>val mk</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.expression_desc -&gt; Parsetree.expression</b></p>

<p><i>val attr</i> : <b>Parsetree.expression -&gt; Parsetree.attribute -&gt; Parsetree.expression</b></p>

<p><i>val ident</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Ast_helper.lid -&gt; Parsetree.expression</b></p>

<p><i>val constant</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.constant -&gt; Parsetree.expression</b></p>

<p><i>val let_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Asttypes.rec_flag -&gt;</b> <b>Parsetree.value_binding list -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val function_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.function_param list -&gt;</b> <b>Parsetree.type_constraint option -&gt;</b> <b>Parsetree.function_body -&gt; Parsetree.expression</b></p>

<p><i>val apply</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt;</b> <b>(Asttypes.arg_label * Parsetree.expression) list -&gt; Parsetree.expression</b></p>

<p><i>val match_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt; Parsetree.case list -&gt; Parsetree.expression</b></p>

<p><i>val try_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt; Parsetree.case list -&gt; Parsetree.expression</b></p>

<p><i>val tuple</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>(string option * Parsetree.expression) list -&gt; Parsetree.expression</b></p>

<p><i>val construct</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.lid -&gt; Parsetree.expression option -&gt; Parsetree.expression</b></p>

<p><i>val variant</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Asttypes.label -&gt; Parsetree.expression option -&gt; Parsetree.expression</b></p>

<p><i>val record</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>(Ast_helper.lid * Parsetree.expression) list -&gt;</b> <b>Parsetree.expression option -&gt; Parsetree.expression</b></p>

<p><i>val field</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt; Ast_helper.lid -&gt; Parsetree.expression</b></p>

<p><i>val setfield</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt;</b> <b>Ast_helper.lid -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val array</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.expression list -&gt; Parsetree.expression</b></p>

<p><i>val ifthenelse</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt;</b> <b>Parsetree.expression -&gt; Parsetree.expression option -&gt; Parsetree.expression</b></p>

<p><i>val sequence</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val while_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val for_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.pattern -&gt;</b> <b>Parsetree.expression -&gt;</b> <b>Parsetree.expression -&gt;</b> <b>Asttypes.direction_flag -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val coerce</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt;</b> <b>Parsetree.core_type option -&gt; Parsetree.core_type -&gt; Parsetree.expression</b></p>

<p><i>val constraint_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt; Parsetree.core_type -&gt; Parsetree.expression</b></p>

<p><i>val send</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt; Ast_helper.str -&gt; Parsetree.expression</b></p>

<p><i>val new_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Ast_helper.lid -&gt; Parsetree.expression</b></p>

<p><i>val setinstvar</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.str -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val override</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>(Ast_helper.str * Parsetree.expression) list -&gt; Parsetree.expression</b></p>

<p><i>val letmodule</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.str_opt -&gt;</b> <b>Parsetree.module_expr -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val letexception</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.extension_constructor -&gt;</b> <b>Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val assert_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val lazy_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val poly</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.expression -&gt; Parsetree.core_type option -&gt; Parsetree.expression</b></p>

<p><i>val object_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.class_structure -&gt; Parsetree.expression</b></p>

<p><i>val newtype</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Ast_helper.str -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val pack</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.module_expr -&gt;</b> <b>Parsetree.package_type option -&gt; Parsetree.expression</b></p>

<p><i>val open_</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.open_declaration -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val letop</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt;</b> <b>Parsetree.binding_op -&gt;</b> <b>Parsetree.binding_op list -&gt; Parsetree.expression -&gt; Parsetree.expression</b></p>

<p><i>val extension</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; Parsetree.extension -&gt; Parsetree.expression</b></p>

<p><i>val unreachable</i> : <b>?loc:Ast_helper.loc -&gt;</b> <b>?attrs:Ast_helper.attrs -&gt; unit -&gt; Parsetree.expression</b></p>

<p><i>val case</i> : <b>Parsetree.pattern -&gt;</b> <b>?guard:Parsetree.expression -&gt; Parsetree.expression -&gt; Parsetree.case</b></p>

<p><i>val binding_op</i> : <b>Ast_helper.str -&gt;</b> <b>Parsetree.pattern -&gt;</b> <b>Parsetree.expression -&gt; Ast_helper.loc -&gt; Parsetree.binding_op</b></p>
