---
title: "Lexer(3)"
name: "lexer"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lexer/"
description: "Lexer – The lexical analyzer"
---

<p>Lexer – The lexical analyzer</p> <h2>Module</h2>
<p>Module Lexer</p> <h2>Documentation</h2>
<p>Module <b>Lexer</b> <br/> : <b>sig end</b></p>

<p>The lexical analyzer</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>val init</i> : <b>?keyword_edition:(int * int) option * string list -&gt; unit -&gt; unit</b></p>

<p><i>val token</i> : <b>Lexing.lexbuf -&gt; Parser.token</b></p>

<p><i>val skip_hash_bang</i> : <b>Lexing.lexbuf -&gt; unit</b></p>

<p><i>type error</i> = <br/> | Illegal_character <b>of</b> <b>char</b> <br/> | Illegal_escape <b>of</b> <b>string * string option</b> <br/> | Reserved_sequence <b>of</b> <b>string * string option</b> <br/> | Unterminated_comment <b>of</b> <b>Location.t</b> <br/> | Unterminated_string <br/> | Unterminated_string_in_comment <b>of</b> <b>Location.t * Location.t</b> <br/> | Empty_character_literal <br/> | Keyword_as_label <b>of</b> <b>string</b> <br/> | Capitalized_label <b>of</b> <b>string</b> <br/> | Invalid_literal <b>of</b> <b>string</b> <br/> | Invalid_directive <b>of</b> <b>string * string option</b> <br/> | Invalid_encoding <b>of</b> <b>string</b> <br/> | Invalid_char_in_ident <b>of</b> <b>Uchar.t</b> <br/> | Non_lowercase_delimiter <b>of</b> <b>string</b> <br/> | Capitalized_raw_identifier <b>of</b> <b>string</b> <br/> | Unknown_keyword <b>of</b> <b>string</b></p>

<p><i>exception Error</i> <b>of</b> <b>error * Location.t</b></p>

<p><i>val in_comment</i> : <b>unit -&gt; bool</b></p>

<p><i>val in_string</i> : <b>unit -&gt; bool</b></p>

<p><i>val is_keyword</i> : <b>string -&gt; bool</b></p>

<p><i>val print_warnings</i> : <b>bool ref</b></p>

<p><i>val handle_docstrings</i> : <b>bool ref</b></p>

<p><i>val comments</i> : <b>unit -&gt; (string * Location.t) list</b></p>

<p><i>val token_with_comments</i> : <b>Lexing.lexbuf -&gt; Parser.token</b></p>

<p><i>val set_preprocessor</i> : <b>(unit -&gt; unit) -&gt;</b> <b>((Lexing.lexbuf -&gt; Parser.token) -&gt;</b> <b>Lexing.lexbuf -&gt; Parser.token) -&gt;</b> <b>unit</b></p>
