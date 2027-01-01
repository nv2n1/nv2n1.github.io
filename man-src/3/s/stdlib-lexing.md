---
title: "Stdlib.Lexing(3)"
name: "stdlib-lexing"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-lexing/"
description: "Stdlib.Lexing – no description"
---

<p>Stdlib.Lexing – no description</p> <h2>Module</h2>
<p>Module Stdlib.Lexing</p> <h2>Documentation</h2>
<p>Module <b>Lexing</b> <br/> : <b>(module Stdlib__Lexing)</b></p>

 <h3>Positions</h3>
<p><i>type position</i> = { <br/> pos_fname : <b>string</b> ; <br/> pos_lnum : <b>int</b> ; <br/> pos_bol : <b>int</b> ; <br/> pos_cnum : <b>int</b> ; <br/> }</p>

<p>A value of type <b>position</b> describes a point in a source file. <b>pos_fname</b> is the file name; <b>pos_lnum</b> is the line number; <b>pos_bol</b> is the offset of the beginning of the line (number of characters between the beginning of the lexbuf and the beginning of the line); <b>pos_cnum</b> is the offset of the position (number of characters between the beginning of the lexbuf and the position). The difference between <b>pos_cnum</b> and <b>pos_bol</b> is the character offset within the line (i.e. the column number, assuming each character is one column wide).</p>
<p>See the documentation of type <b>lexbuf</b> for information about how the lexing engine will manage positions.</p>

<p><i>val dummy_pos</i> : <b>position</b></p>
<p>A value of type <b>position</b> , guaranteed to be different from any valid position.</p>

 <h3>Lexer buffers</h3>
<p><i>type lexbuf</i> = { <br/> refill_buff : <b>lexbuf -&gt; unit</b> ;</p>
<p><b>mutable</b> lex_buffer : <b>bytes</b> ;</p>
<p><b>mutable</b> lex_buffer_len : <b>int</b> ;</p>
<p><b>mutable</b> lex_abs_pos : <b>int</b> ;</p>
<p><b>mutable</b> lex_start_pos : <b>int</b> ;</p>
<p><b>mutable</b> lex_curr_pos : <b>int</b> ;</p>
<p><b>mutable</b> lex_last_pos : <b>int</b> ;</p>
<p><b>mutable</b> lex_last_action : <b>int</b> ;</p>
<p><b>mutable</b> lex_eof_reached : <b>bool</b> ;</p>
<p><b>mutable</b> lex_mem : <b>int array</b> ;</p>
<p><b>mutable</b> lex_start_p : <b>position</b> ;</p>
<p><b>mutable</b> lex_curr_p : <b>position</b> ; <br/> }</p>

<p>The type of lexer buffers. A lexer buffer is the argument passed to the scanning functions defined by the generated scanners. The lexer buffer holds the current state of the scanner, plus a function to refill the buffer from the input.</p>
<p>Lexers can optionally maintain the <b>lex_curr_p</b> and <b>lex_start_p</b> position fields. This &quot;position tracking&quot; mode is the default, and it corresponds to passing <b>~with_position:true</b> to functions that create lexer buffers. In this mode, the lexing engine and lexer actions are co-responsible for properly updating the position fields, as described in the next paragraph. When the mode is explicitly disabled (with <b>~with_position:false</b> ), the lexing engine will not touch the position fields and the lexer actions should be careful not to do it either; the <b>lex_curr_p</b> and <b>lex_start_p</b> field will then always hold the <b>dummy_pos</b> invalid position. Not tracking positions avoids allocations and memory writes and can significantly improve the performance of the lexer in contexts where <b>lex_start_p</b> and <b>lex_curr_p</b> are not needed.</p>
<p>Position tracking mode works as follows. At each token, the lexing engine will copy <b>lex_curr_p</b> to <b>lex_start_p</b> , then change the <b>pos_cnum</b> field of <b>lex_curr_p</b> by updating it with the number of characters read since the start of the <b>lexbuf</b> . The other fields are left unchanged by the lexing engine. In order to keep them accurate, they must be initialised before the first use of the lexbuf, and updated by the relevant lexer actions (i.e. at each end of line -- see also <b>new_line</b> ).</p>

<p><i>val from_channel</i> : <b>?with_positions:bool -&gt; in_channel -&gt; lexbuf</b></p>
<p>Create a lexer buffer on the given input channel. <b>Lexing.from_channel inchan</b> returns a lexer buffer which reads from the input channel <b>inchan</b> , at the current reading position.</p>

<p><i>val from_string</i> : <b>?with_positions:bool -&gt; string -&gt; lexbuf</b></p>
<p>Create a lexer buffer which reads from the given string. Reading starts from the first character in the string. An end-of-input condition is generated when the end of the string is reached.</p>

<p><i>val from_function</i> : <b>?with_positions:bool -&gt; (bytes -&gt; int -&gt; int) -&gt; lexbuf</b></p>
<p>Create a lexer buffer with the given function as its reading method. When the scanner needs more characters, it will call the given function, giving it a byte sequence <b>s</b> and a byte count <b>n</b> . The function should put <b>n</b> bytes or fewer in <b>s</b> , starting at index 0, and return the number of bytes provided. A return value of 0 means end of input.</p>

<p><i>val set_position</i> : <b>lexbuf -&gt; position -&gt; unit</b></p>
<p>Set the initial tracked input position for <b>lexbuf</b> to a custom value. Ignores <b>pos_fname</b> . See <b>Lexing.set_filename</b> for changing this field.</p>

<p><b>Since</b> 4.11</p>

<p><i>val set_filename</i> : <b>lexbuf -&gt; string -&gt; unit</b></p>
<p>Set filename in the initial tracked position to <b>file</b> in <b>lexbuf</b> .</p>

<p><b>Since</b> 4.11</p>

<p><i>val with_positions</i> : <b>lexbuf -&gt; bool</b></p>
<p>Tell whether the lexer buffer keeps track of position fields <b>lex_curr_p</b> / <b>lex_start_p</b> , as determined by the corresponding optional argument for functions that create lexer buffers (whose default value is <b>true</b> ).</p>
<p>When <b>with_positions</b> is <b>false</b> , lexer actions should not modify position fields. Doing it nevertheless could re-enable the <b>with_position</b> mode and degrade performances.</p>

 <h3>Functions for lexer semantic actions</h3>
<p>The following functions can be called from the semantic actions of lexer definitions (the ML code enclosed in braces that computes the value returned by lexing functions). They give access to the character string matched by the regular expression associated with the semantic action. These functions must be applied to the argument <b>lexbuf</b> , which, in the code generated by <b>ocamllex</b> , is bound to the lexer buffer passed to the parsing function.</p>
<p><i>val lexeme</i> : <b>lexbuf -&gt; string</b></p>

<p><b>Lexing.lexeme lexbuf</b> returns the string matched by the regular expression.</p>

<p><i>val lexeme_char</i> : <b>lexbuf -&gt; int -&gt; char</b></p>

<p><b>Lexing.lexeme_char lexbuf i</b> returns character number <b>i</b> in the matched string.</p>

<p><i>val lexeme_start</i> : <b>lexbuf -&gt; int</b></p>

<p><b>Lexing.lexeme_start lexbuf</b> returns the offset in the input stream of the first character of the matched string. The first character of the stream has offset 0.</p>

<p><i>val lexeme_end</i> : <b>lexbuf -&gt; int</b></p>

<p><b>Lexing.lexeme_end lexbuf</b> returns the offset in the input stream of the character following the last character of the matched string. The first character of the stream has offset 0.</p>

<p><i>val lexeme_start_p</i> : <b>lexbuf -&gt; position</b></p>
<p>Like <b>lexeme_start</b> , but return a complete <b>position</b> instead of an offset. When position tracking is disabled, the function returns <b>dummy_pos</b> .</p>

<p><i>val lexeme_end_p</i> : <b>lexbuf -&gt; position</b></p>
<p>Like <b>lexeme_end</b> , but return a complete <b>position</b> instead of an offset. When position tracking is disabled, the function returns <b>dummy_pos</b> .</p>

<p><i>val new_line</i> : <b>lexbuf -&gt; unit</b></p>
<p>Update the <b>lex_curr_p</b> field of the lexbuf to reflect the start of a new line. You can call this function in the semantic action of the rule that matches the end-of-line character. The function does nothing when position tracking is disabled.</p>

<p><b>Since</b> 3.11</p>

 <h3>Miscellaneous functions</h3>
<p><i>val flush_input</i> : <b>lexbuf -&gt; unit</b></p>
<p>Discard the contents of the buffer and reset the current position to 0. The next use of the lexbuf will trigger a refill.</p>
