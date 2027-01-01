---
title: "Parser.Incremental(3)"
name: "parser-incremental"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parser-incremental/"
description: "Parser.Incremental – no description"
---

<p>Parser.Incremental – no description</p> <h2>Module</h2>
<p>Module Parser.Incremental</p> <h2>Documentation</h2>
<p>Module <b>Incremental</b> <br/> : <b>sig end</b></p>

<p><i>val use_file</i> : <b>Lexing.position -&gt;</b> <b>Parsetree.toplevel_phrase list Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val toplevel_phrase</i> : <b>Lexing.position -&gt;</b> <b>Parsetree.toplevel_phrase Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val parse_val_longident</i> : <b>Lexing.position -&gt; Longident.t Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val parse_pattern</i> : <b>Lexing.position -&gt;</b> <b>Parsetree.pattern Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val parse_mty_longident</i> : <b>Lexing.position -&gt; Longident.t Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val parse_module_type</i> : <b>Lexing.position -&gt;</b> <b>Parsetree.module_type Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val parse_module_expr</i> : <b>Lexing.position -&gt;</b> <b>Parsetree.module_expr Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val parse_mod_longident</i> : <b>Lexing.position -&gt; Longident.t Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val parse_mod_ext_longident</i> : <b>Lexing.position -&gt; Longident.t Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val parse_expression</i> : <b>Lexing.position -&gt;</b> <b>Parsetree.expression Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val parse_core_type</i> : <b>Lexing.position -&gt;</b> <b>Parsetree.core_type Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val parse_constr_longident</i> : <b>Lexing.position -&gt; Longident.t Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val parse_any_longident</i> : <b>Lexing.position -&gt; Longident.t Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val interface</i> : <b>Lexing.position -&gt;</b> <b>Parsetree.signature Parser.MenhirInterpreter.checkpoint</b></p>

<p><i>val implementation</i> : <b>Lexing.position -&gt;</b> <b>Parsetree.structure Parser.MenhirInterpreter.checkpoint</b></p>
