---
title: "Parse(3)"
name: "parse"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse/"
description: "Parse – Entry points in the parser"
---

<p>Parse – Entry points in the parser</p> <h2>Module</h2>
<p>Module Parse</p> <h2>Documentation</h2>
<p>Module <b>Parse</b> <br/> : <b>sig end</b></p>

<p>Entry points in the parser</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>val implementation</i> : <b>Lexing.lexbuf -&gt; Parsetree.structure</b></p>

<p><i>val interface</i> : <b>Lexing.lexbuf -&gt; Parsetree.signature</b></p>

<p><i>val toplevel_phrase</i> : <b>Lexing.lexbuf -&gt; Parsetree.toplevel_phrase</b></p>

<p><i>val use_file</i> : <b>Lexing.lexbuf -&gt; Parsetree.toplevel_phrase list</b></p>

<p><i>val core_type</i> : <b>Lexing.lexbuf -&gt; Parsetree.core_type</b></p>

<p><i>val expression</i> : <b>Lexing.lexbuf -&gt; Parsetree.expression</b></p>

<p><i>val pattern</i> : <b>Lexing.lexbuf -&gt; Parsetree.pattern</b></p>

<p><i>val module_type</i> : <b>Lexing.lexbuf -&gt; Parsetree.module_type</b></p>

<p><i>val module_expr</i> : <b>Lexing.lexbuf -&gt; Parsetree.module_expr</b></p>

<p>The functions below can be used to parse Longident safely.</p>
<p><i>val longident</i> : <b>Lexing.lexbuf -&gt; Longident.t</b></p>
<p>The function <b>longident</b> is guaranteed to parse all subclasses of <b>Longident.t</b> used in OCaml: values, constructors, simple or extended module paths, and types or module types.</p>
<p>However, this function accepts inputs which are not accepted by the compiler, because they combine functor applications and infix operators. In valid OCaml syntax, only value-level identifiers may end with infix operators <b>Foo.( + )</b> . Moreover, in value-level identifiers the module path <b>Foo</b> must be simple ( <b>M.N</b> rather than <b>F(X)</b> ): functor applications may only appear in type-level identifiers. As a consequence, a path such as <b>F(X).( + )</b> is not a valid OCaml identifier; but it is accepted by this function.</p>

<p>The next functions are specialized to a subclass of <b>Longident.t</b></p>

<p><i>val val_ident</i> : <b>Lexing.lexbuf -&gt; Longident.t</b></p>
<p>This function parses a syntactically valid path for a value. For instance, <b>x</b> , <b>M.x</b> , and <b>(+.)</b> are valid. Contrarily, <b>M.A</b> , <b>F(X).x</b> , and <b>true</b> are rejected.</p>
<p>Longident for OCaml's value cannot contain functor application. The last component of the <b>Longident.t</b> is not capitalized, but can be an operator <b>A.Path.To.(.%.%.(;..)&lt;-)</b></p>

<p><i>val constr_ident</i> : <b>Lexing.lexbuf -&gt; Longident.t</b></p>
<p>This function parses a syntactically valid path for a variant constructor. For instance, <b>A</b> , <b>M.A</b> and <b>M.(::)</b> are valid, but both <b>M.a</b> and <b>F(X).A</b> are rejected.</p>
<p>Longident for OCaml's variant constructors cannot contain functor application. The last component of the <b>Longident.t</b> is capitalized, or it may be one the special constructors: <b>true</b> , <b>false</b> , <b>()</b> , <b>[]</b> , <b>(::)</b> . Among those special constructors, only <b>(::)</b> can be prefixed by a module path ( <b>A.B.C.(::)</b> ).</p>

<p><i>val simple_module_path</i> : <b>Lexing.lexbuf -&gt; Longident.t</b></p>
<p>This function parses a syntactically valid path for a module. For instance, <b>A</b> , and <b>M.A</b> are valid, but both <b>M.a</b> and <b>F(X).A</b> are rejected.</p>
<p>Longident for OCaml's module cannot contain functor application. The last component of the <b>Longident.t</b> is capitalized.</p>

<p><i>val extended_module_path</i> : <b>Lexing.lexbuf -&gt; Longident.t</b></p>
<p>This function parse syntactically valid path for an extended module. For instance, <b>A.B</b> and <b>F(A).B</b> are valid. Contrarily, <b>(.%())</b> or <b>[]</b> are both rejected.</p>
<p>The last component of the <b>Longident.t</b> is capitalized.</p>

<p><i>val type_ident</i> : <b>Lexing.lexbuf -&gt; Longident.t</b></p>
<p>This function parse syntactically valid path for a type or a module type. For instance, <b>A</b> , <b>t</b> , <b>M.t</b> and <b>F(X).t</b> are valid. Contrarily, <b>(.%())</b> or <b>[]</b> are both rejected.</p>
<p>In path for type and module types, only operators and special constructors are rejected.</p>
