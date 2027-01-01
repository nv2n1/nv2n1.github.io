---
title: "Stdlib.Parsing(3)"
name: "stdlib-parsing"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-parsing/"
description: "Stdlib.Parsing – no description"
---

<p>Stdlib.Parsing – no description</p> <h2>Module</h2>
<p>Module Stdlib.Parsing</p> <h2>Documentation</h2>
<p>Module <b>Parsing</b> <br/> : <b>(module Stdlib__Parsing)</b></p>

<p><i>val symbol_start</i> : <b>unit -&gt; int</b></p>

<p><b>symbol_start</b> and <b>Parsing.symbol_end</b> are to be called in the action part of a grammar rule only. They return the offset of the string that matches the left-hand side of the rule: <b>symbol_start()</b> returns the offset of the first character; <b>symbol_end()</b> returns the offset after the last character. The first character in a file is at offset 0.</p>

<p><i>val symbol_end</i> : <b>unit -&gt; int</b></p>
<p>See <b>Parsing.symbol_start</b> .</p>

<p><i>val rhs_start</i> : <b>int -&gt; int</b></p>
<p>Same as <b>Parsing.symbol_start</b> and <b>Parsing.symbol_end</b> , but return the offset of the string matching the <b>n</b> th item on the right-hand side of the rule, where <b>n</b> is the integer parameter to <b>rhs_start</b> and <b>rhs_end</b> . <b>n</b> is 1 for the leftmost item.</p>

<p><i>val rhs_end</i> : <b>int -&gt; int</b></p>
<p>See <b>Parsing.rhs_start</b> .</p>

<p><i>val symbol_start_pos</i> : <b>unit -&gt; Lexing.position</b></p>
<p>Same as <b>symbol_start</b> , but return a <b>position</b> instead of an offset.</p>

<p><i>val symbol_end_pos</i> : <b>unit -&gt; Lexing.position</b></p>
<p>Same as <b>symbol_end</b> , but return a <b>position</b> instead of an offset.</p>

<p><i>val rhs_start_pos</i> : <b>int -&gt; Lexing.position</b></p>
<p>Same as <b>rhs_start</b> , but return a <b>position</b> instead of an offset.</p>

<p><i>val rhs_end_pos</i> : <b>int -&gt; Lexing.position</b></p>
<p>Same as <b>rhs_end</b> , but return a <b>position</b> instead of an offset.</p>

<p><i>val clear_parser</i> : <b>unit -&gt; unit</b></p>
<p>Empty the parser stack. Call it just after a parsing function has returned, to remove all pointers from the parser stack to structures that were built by semantic actions during parsing. This is optional, but lowers the memory requirements of the programs.</p>

<p><i>exception Parse_error</i></p>

<p>Raised when a parser encounters a syntax error. Can also be raised from the action part of a grammar rule, to initiate error recovery.</p>

<p><i>val set_trace</i> : <b>bool -&gt; bool</b></p>
<p>Control debugging support for <b>ocamlyacc</b> -generated parsers. After <b>Parsing.set_trace true</b> , the pushdown automaton that executes the parsers prints a trace of its actions (reading a token, shifting a state, reducing by a rule) on standard output. <b>Parsing.set_trace false</b> turns this debugging trace off. The boolean returned is the previous state of the trace flag.</p>

<p><b>Since</b> 3.11</p>
