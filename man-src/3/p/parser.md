---
title: "Parser(3)"
name: "parser"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parser/"
description: "Parser – no description"
---

<p>Parser – no description</p> <h2>Module</h2>
<p>Module Parser</p> <h2>Documentation</h2>
<p>Module <b>Parser</b> <br/> : <b>sig end</b></p>

<p><i>type token</i> = <br/> | WITH <br/> | WHILE <br/> | WHEN <br/> | VIRTUAL <br/> | VAL <br/> | UNDERSCORE <br/> | UIDENT <b>of</b> <b>string</b> <br/> | TYPE <br/> | TRY <br/> | TRUE <br/> | TO <br/> | TILDE <br/> | THEN <br/> | STRUCT <br/> | STRING <b>of</b> <b>(string * Location.t * string option)</b> <br/> | STAR <br/> | SIG <br/> | SEMISEMI <br/> | SEMI <br/> | RPAREN <br/> | REC <br/> | RBRACKET <br/> | RBRACE <br/> | QUOTED_STRING_ITEM <b>of</b> <b>(string * Location.t * string * Location.t * string option)</b> <br/> | QUOTED_STRING_EXPR <b>of</b> <b>(string * Location.t * string * Location.t * string option)</b> <br/> | QUOTE <br/> | QUESTION <br/> | PRIVATE <br/> | PREFIXOP <b>of</b> <b>string</b> <br/> | PLUSEQ <br/> | PLUSDOT <br/> | PLUS <br/> | PERCENT <br/> | OR <br/> | OPTLABEL <b>of</b> <b>string</b> <br/> | OPEN <br/> | OF <br/> | OBJECT <br/> | NONREC <br/> | NEW <br/> | MUTABLE <br/> | MODULE <br/> | MINUSGREATER <br/> | MINUSDOT <br/> | MINUS <br/> | METHOD <br/> | METAOCAML_ESCAPE <br/> | METAOCAML_BRACKET_OPEN <br/> | METAOCAML_BRACKET_CLOSE <br/> | MATCH <br/> | LPAREN <br/> | LIDENT <b>of</b> <b>string</b> <br/> | LETOP <b>of</b> <b>string</b> <br/> | LET <br/> | LESSMINUS <br/> | LESS <br/> | LBRACKETPERCENTPERCENT <br/> | LBRACKETPERCENT <br/> | LBRACKETLESS <br/> | LBRACKETGREATER <br/> | LBRACKETBAR <br/> | LBRACKETATATAT <br/> | LBRACKETATAT <br/> | LBRACKETAT <br/> | LBRACKET <br/> | LBRACELESS <br/> | LBRACE <br/> | LAZY <br/> | LABEL <b>of</b> <b>string</b> <br/> | INT <b>of</b> <b>(string * char option)</b> <br/> | INITIALIZER <br/> | INHERIT <br/> | INFIXOP4 <b>of</b> <b>string</b> <br/> | INFIXOP3 <b>of</b> <b>string</b> <br/> | INFIXOP2 <b>of</b> <b>string</b> <br/> | INFIXOP1 <b>of</b> <b>string</b> <br/> | INFIXOP0 <b>of</b> <b>string</b> <br/> | INCLUDE <br/> | IN <br/> | IF <br/> | HASHOP <b>of</b> <b>string</b> <br/> | HASH <br/> | GREATERRBRACKET <br/> | GREATERRBRACE <br/> | GREATER <br/> | FUNCTOR <br/> | FUNCTION <br/> | FUN <br/> | FOR <br/> | FLOAT <b>of</b> <b>(string * char option)</b> <br/> | FALSE <br/> | EXTERNAL <br/> | EXCEPTION <br/> | EQUAL <br/> | EOL <br/> | EOF <br/> | END <br/> | ELSE <br/> | EFFECT <br/> | DOWNTO <br/> | DOTOP <b>of</b> <b>string</b> <br/> | DOTDOT <br/> | DOT <br/> | DONE <br/> | DOCSTRING <b>of</b> <b>Docstrings.docstring</b> <br/> | DO <br/> | CONSTRAINT <br/> | COMMENT <b>of</b> <b>(string * Location.t)</b> <br/> | COMMA <br/> | COLONGREATER <br/> | COLONEQUAL <br/> | COLONCOLON <br/> | COLON <br/> | CLASS <br/> | CHAR <b>of</b> <b>char</b> <br/> | BEGIN <br/> | BARRBRACKET <br/> | BARBAR <br/> | BAR <br/> | BANG <br/> | BACKQUOTE <br/> | ASSERT <br/> | AS <br/> | ANDOP <b>of</b> <b>string</b> <br/> | AND <br/> | AMPERSAND <br/> | AMPERAMPER</p>

<p><i>exception Error</i></p>

<p><i>val use_file</i> : <b>(Lexing.lexbuf -&gt; token) -&gt;</b> <b>Lexing.lexbuf -&gt; Parsetree.toplevel_phrase list</b></p>

<p><i>val toplevel_phrase</i> : <b>(Lexing.lexbuf -&gt; token) -&gt;</b> <b>Lexing.lexbuf -&gt; Parsetree.toplevel_phrase</b></p>

<p><i>val parse_val_longident</i> : <b>(Lexing.lexbuf -&gt; token) -&gt; Lexing.lexbuf -&gt; Longident.t</b></p>

<p><i>val parse_pattern</i> : <b>(Lexing.lexbuf -&gt; token) -&gt;</b> <b>Lexing.lexbuf -&gt; Parsetree.pattern</b></p>

<p><i>val parse_mty_longident</i> : <b>(Lexing.lexbuf -&gt; token) -&gt; Lexing.lexbuf -&gt; Longident.t</b></p>

<p><i>val parse_module_type</i> : <b>(Lexing.lexbuf -&gt; token) -&gt;</b> <b>Lexing.lexbuf -&gt; Parsetree.module_type</b></p>

<p><i>val parse_module_expr</i> : <b>(Lexing.lexbuf -&gt; token) -&gt;</b> <b>Lexing.lexbuf -&gt; Parsetree.module_expr</b></p>

<p><i>val parse_mod_longident</i> : <b>(Lexing.lexbuf -&gt; token) -&gt; Lexing.lexbuf -&gt; Longident.t</b></p>

<p><i>val parse_mod_ext_longident</i> : <b>(Lexing.lexbuf -&gt; token) -&gt; Lexing.lexbuf -&gt; Longident.t</b></p>

<p><i>val parse_expression</i> : <b>(Lexing.lexbuf -&gt; token) -&gt;</b> <b>Lexing.lexbuf -&gt; Parsetree.expression</b></p>

<p><i>val parse_core_type</i> : <b>(Lexing.lexbuf -&gt; token) -&gt;</b> <b>Lexing.lexbuf -&gt; Parsetree.core_type</b></p>

<p><i>val parse_constr_longident</i> : <b>(Lexing.lexbuf -&gt; token) -&gt; Lexing.lexbuf -&gt; Longident.t</b></p>

<p><i>val parse_any_longident</i> : <b>(Lexing.lexbuf -&gt; token) -&gt; Lexing.lexbuf -&gt; Longident.t</b></p>

<p><i>val interface</i> : <b>(Lexing.lexbuf -&gt; token) -&gt;</b> <b>Lexing.lexbuf -&gt; Parsetree.signature</b></p>

<p><i>val implementation</i> : <b>(Lexing.lexbuf -&gt; token) -&gt;</b> <b>Lexing.lexbuf -&gt; Parsetree.structure</b></p>

<p><i>module MenhirInterpreter :</i> <b>sig end</b></p>

<p><i>module Incremental :</i> <b>sig end</b></p>
