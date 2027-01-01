---
title: "pt_rdengine(3)"
name: "pt_rdengine"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_rdengine/"
description: "pt::rde – Parsing Runtime Support, PARAM based"
---

<p>pt::rde – Parsing Runtime Support, PARAM based</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pt::rde ?1.2?</p><p>package require snit</p><p>package require struct::stack 1.6</p><p>package require pt::ast 1.2</p><p>::pt::rde objectName</p><p>objectName destroy</p><p>objectName reset chan</p><p>objectName complete</p><p>objectName chan</p><p>objectName line</p><p>objectName column</p><p>objectName current</p><p>objectName location</p><p>objectName locations</p><p>objectName ok</p><p>objectName value</p><p>objectName error</p><p>objectName errors</p><p>objectName tokens ?from ?to??</p><p>objectName symbols</p><p>objectName known</p><p>objectName reducible</p><p>objectName asts</p><p>objectName ast</p><p>objectName position loc</p><p>objectName i_input_next msg</p><p>objectName i_test_alnum</p><p>objectName i_test_alpha</p><p>objectName i_test_ascii</p><p>objectName i_test_char char</p><p>objectName i_test_ddigit</p><p>objectName i_test_digit</p><p>objectName i_test_graph</p><p>objectName i_test_lower</p><p>objectName i_test_print</p><p>objectName i_test_punct</p><p>objectName i_test_range chars chare</p><p>objectName i_test_space</p><p>objectName i_test_upper</p><p>objectName i_test_wordchar</p><p>objectName i_test_xdigit</p><p>objectName i_error_clear</p><p>objectName i_error_push</p><p>objectName i_error_pop_merge</p><p>objectName i_error_nonterminal symbol</p><p>objectName i_status_ok</p><p>objectName i_status_fail</p><p>objectName i_status_negate</p><p>objectName i_loc_push</p><p>objectName i_loc_pop_discard</p><p>objectName i_loc_pop_rewind</p><p>objectName i:ok_loc_pop_rewind</p><p>objectName i_loc_pop_rewind/discard</p><p>objectName i_symbol_restore symbol</p><p>objectName i_symbol_save symbol</p><p>objectName i_value_clear</p><p>objectName i_value_clear/leaf</p><p>objectName i_value_clear/reduce</p><p>objectName i:ok_ast_value_push</p><p>objectName i_ast_push</p><p>objectName i_ast_pop_rewind</p><p>objectName i:fail_ast_pop_rewind</p><p>objectName i_ast_pop_rewind/discard</p><p>objectName i_ast_pop_discard</p><p>objectName i_ast_pop_discard/rewind</p><p>objectName i:ok_continue</p><p>objectName i:fail_continue</p><p>objectName i:fail_return</p><p>objectName i:ok_return</p><p>objectName si:void_state_push</p><p>objectName si:void2_state_push</p><p>objectName si:value_state_push</p><p>objectName si:void_state_merge</p><p>objectName si:void_state_merge_ok</p><p>objectName si:value_state_merge</p><p>objectName si:value_notahead_start</p><p>objectName si:void_notahead_exit</p><p>objectName si:value_notahead_exit</p><p>objectName si:kleene_abort</p><p>objectName si:kleene_close</p><p>objectName si:voidvoid_branch</p><p>objectName si:voidvalue_branch</p><p>objectName si:valuevoid_branch</p><p>objectName si:valuevalue_branch</p><p>objectName si:voidvoid_part</p><p>objectName si:voidvalue_part</p><p>objectName si:valuevalue_part</p><p>objectName si:value_symbol_start symbol</p><p>objectName si:value_void_symbol_start symbol</p><p>objectName si:void_symbol_start symbol</p><p>objectName si:void_void_symbol_start symbol</p><p>objectName si:reduce_symbol_end symbol</p><p>objectName si:void_leaf_symbol_end symbol</p><p>objectName si:value_leaf_symbol_end symbol</p><p>objectName si:value_clear_symbol_end symbol</p><p>objectName si:void_clear_symbol_end symbol</p><p>objectName si:next_char tok</p><p>objectName si:next_range toks toke</p><p>objectName si:next_alnum</p><p>objectName si:next_alpha</p><p>objectName si:next_ascii</p><p>objectName si:next_ddigit</p><p>objectName si:next_digit</p><p>objectName si:next_graph</p><p>objectName si:next_lower</p><p>objectName si:next_print</p><p>objectName si:next_punct</p><p>objectName si:next_space</p><p>objectName si:next_upper</p><p>objectName si:next_wordchar</p><p>objectName si:next_xdigit</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides a class whose instances provide the runtime support for recursive descent parsers with backtracking, as is needed for the execution of, for example, parsing expression grammars. It implements the <i>PackRat Machine Specification</i>, as such that document is <i>required</i> reading to understand both this manpage, and the package itself. The description below does make numerous shorthand references to the PARAM's instructions and the various parts of its architectural state.</p>
<p>The package resides in the Execution section of the Core Layer of Parser Tools.</p>
<p>IMAGE: arch_core_transform</p>
<p>Note: This package not only has the standard Tcl implementation, but also an accelerator, i.e. a C implementation, based on Critcl.</p> <h3>CLASS API</h3>
<p>The package exports the API described here.</p>
<dl> 
<dt><b>::pt::rde</b> <i>objectName</i></dt> 
<dd>The command creates a new runtime object for a recursive descent parser with backtracking and returns the fully qualified name of the object command as its result. The API of this object command is described in the section <b>Object API</b>. It may be used to invoke various operations on the object.</dd>
</dl> <h3>OBJECT API</h3>
<p>All objects created by this package provide the following 63 methods for the manipulation and querying of their state, which is, in essence the architectural state of a PARAM.</p>
<p>First some general methods and the state accessors.</p>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object, releasing all claimed memory, and deleting the associated object command.</dd> 
<dt><i>objectName</i> <b>reset</b> <i>chan</i></dt> 
<dd>This method resets the state of the runtme to its defaults, preparing it for the parsing of the character in the channel <i>chan</i>, which becomes IN. <p>Note here that the Parser Tools are based on Tcl 8.5+. In other words, the channel argument is not restricted to files, sockets, etc. We have the full power of <i>reflected channels</i> available.</p> <p>It should also be noted that the parser pulls the characters from the input stream as it needs them. If a parser created by this package has to be operated in a push aka event-driven manner it will be necessary to go to Tcl 8.6+ and use the <b>coroutine::auto</b> to wrap it into a coroutine where <b>read</b> is properly changed for push-operation.</p> </dd> 
<dt><i>objectName</i> <b>complete</b></dt> 
<dd>This method completes parsing, either returning the AST made from the elements of ARS, or throwing an error containing the current ER.</dd> 
<dt><i>objectName</i> <b>chan</b></dt> 
<dd>This method returns the handle of the channel which is IN.</dd> 
<dt><i>objectName</i> <b>line</b></dt> 
<dd>This method returns the line number for the position IN is currently at. Note that this may not match with the line number for CL, due to backtracking.</dd> 
<dt><i>objectName</i> <b>column</b></dt> 
<dd>This method returns the column for the position IN is currently at. Note that this may not match with the column for CL, due to backtracking.</dd> 
<dt><i>objectName</i> <b>current</b></dt> 
<dd>This method returns CC.</dd> 
<dt><i>objectName</i> <b>location</b></dt> 
<dd>This method returns CL.</dd> 
<dt><i>objectName</i> <b>locations</b></dt> 
<dd>This method returns the LS. The topmost entry of the stack will be the first element of the returned list.</dd> 
<dt><i>objectName</i> <b>ok</b></dt> 
<dd>This method returns ST.</dd> 
<dt><i>objectName</i> <b>value</b></dt> 
<dd>This method returns SV.</dd> 
<dt><i>objectName</i> <b>error</b></dt> 
<dd>This method returns ER. This is either the empty string for an empty ER, or a list of 2 elements, the location the error is for, and a set of messages which specify which symbols were expected at the location. The messages are encoded as one of the possible atomic parsing expressions (special operators, terminal, range, and nonterminal operator).</dd> 
<dt><i>objectName</i> <b>errors</b></dt> 
<dd>This method returns ES. The topmost entry of the stack will be the first element of the returned list. Each entry is encoded as described for <b>error</b>.</dd> 
<dt><i>objectName</i> <b>tokens</b> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>This method returns the part of TC for the range of locations of IN starting at <i>from</i> and ending at <i>to</i>. If <i>to</i> is not specified it is taken as identical to <i>from</i>. If neither argument is specified the whole of TC is returned. <p>Each token in the returned list is a list of three elements itself, containing the character at the location, and the associated line and column numbers, in this order.</p> </dd> 
<dt><i>objectName</i> <b>symbols</b></dt> 
<dd>This method returns a dictionary containing NC. Keys are two-element lists containing nonterminal symbol and location, in this order. The values are 4-tuples containing CL, ST, ER, and SV, in this order. ER is encoded as specified for the method <b>error</b>.</dd> 
<dt><i>objectName</i> <b>known</b></dt> 
<dd>This method returns a list containing the keys of SC. They are encoded in the same manner as is done by method <b>symbols</b>.</dd> 
<dt><i>objectName</i> <b>reducible</b></dt> 
<dd>This method returns ARS. The topmost entry of the stack will be the first element of the returned list</dd> 
<dt><i>objectName</i> <b>asts</b></dt> 
<dd>This method returns AS. The topmost entry of the stack will be the first element of the returned list</dd> 
<dt><i>objectName</i> <b>ast</b></dt> 
<dd>This is a convenience method returning the topmost element of ARS.</dd> 
<dt><i>objectName</i> <b>position</b> <i>loc</i></dt> 
<dd>This method returns the line and column numbers for the specified location of IN, assuming that this location has already been reached during the parsing process.</dd>
</dl>
<p>The following methods implement all PARAM instructions. They all have the prefix &quot;i_&quot;.</p>
<p>The control flow is mainly provided by Tcl's builtin commands, like <b>if</b>, <b>while</b>, etc., plus a few guarded variants of PARAM instructions and Tcl commands.. That means that these instruction variants will do nothing if their guard condition is not fulfilled. They can be recognized by the prefix &quot;i:ok_&quot; and &quot;i:fail_&quot;, which denote the value ST has to have for the instruction to execute.</p>
<p>The instructions are listed in the same order they occur in the <i>PackRat Machine Specification</i>, with the guard variants listed after their regular implementation, if any, or in their place.</p>
<dl> 
<dt><i>objectName</i> <b>i_input_next</b> <i>msg</i></dt> 
<dd>This method implements the PARAM instruction <b>input_next</b>.</dd> 
<dt><i>objectName</i> <b>i_test_alnum</b></dt> 
<dd>This method implements the PARAM instruction <b>test_alnum</b>.</dd> 
<dt><i>objectName</i> <b>i_test_alpha</b></dt> 
<dd>This method implements the PARAM instruction <b>test_alpha</b>.</dd> 
<dt><i>objectName</i> <b>i_test_ascii</b></dt> 
<dd>This method implements the PARAM instruction <b>test_ascii</b>.</dd> 
<dt><i>objectName</i> <b>i_test_char</b> <i>char</i></dt> 
<dd>This method implements the PARAM instruction <b>test_char</b>.</dd> 
<dt><i>objectName</i> <b>i_test_ddigit</b></dt> 
<dd>This method implements the PARAM instruction <b>test_ddigit</b>.</dd> 
<dt><i>objectName</i> <b>i_test_digit</b></dt> 
<dd>This method implements the PARAM instruction <b>test_digit</b>.</dd> 
<dt><i>objectName</i> <b>i_test_graph</b></dt> 
<dd>This method implements the PARAM instruction <b>test_graph</b>.</dd> 
<dt><i>objectName</i> <b>i_test_lower</b></dt> 
<dd>This method implements the PARAM instruction <b>test_lower</b>.</dd> 
<dt><i>objectName</i> <b>i_test_print</b></dt> 
<dd>This method implements the PARAM instruction <b>test_print</b>.</dd> 
<dt><i>objectName</i> <b>i_test_punct</b></dt> 
<dd>This method implements the PARAM instruction <b>test_punct</b>.</dd> 
<dt><i>objectName</i> <b>i_test_range</b> <i>chars</i> <i>chare</i></dt> 
<dd>This method implements the PARAM instruction <b>test_range</b>.</dd> 
<dt><i>objectName</i> <b>i_test_space</b></dt> 
<dd>This method implements the PARAM instruction <b>test_space</b>.</dd> 
<dt><i>objectName</i> <b>i_test_upper</b></dt> 
<dd>This method implements the PARAM instruction <b>test_upper</b>.</dd> 
<dt><i>objectName</i> <b>i_test_wordchar</b></dt> 
<dd>This method implements the PARAM instruction <b>test_wordchar</b>.</dd> 
<dt><i>objectName</i> <b>i_test_xdigit</b></dt> 
<dd>This method implements the PARAM instruction <b>test_xdigit</b>.</dd> 
<dt><i>objectName</i> <b>i_error_clear</b></dt> 
<dd>This method implements the PARAM instruction <b>error_clear</b>.</dd> 
<dt><i>objectName</i> <b>i_error_push</b></dt> 
<dd>This method implements the PARAM instruction <b>error_push</b>.</dd> 
<dt><i>objectName</i> <b>i_error_pop_merge</b></dt> 
<dd>This method implements the PARAM instruction <b>error_pop_merge</b>.</dd> 
<dt><i>objectName</i> <b>i_error_nonterminal</b> <i>symbol</i></dt> 
<dd>This method implements the PARAM instruction <b>error_nonterminal</b>.</dd> 
<dt><i>objectName</i> <b>i_status_ok</b></dt> 
<dd>This method implements the PARAM instruction <b>status_ok</b>.</dd> 
<dt><i>objectName</i> <b>i_status_fail</b></dt> 
<dd>This method implements the PARAM instruction <b>status_fail</b>.</dd> 
<dt><i>objectName</i> <b>i_status_negate</b></dt> 
<dd>This method implements the PARAM instruction <b>status_negate</b>.</dd> 
<dt><i>objectName</i> <b>i_loc_push</b></dt> 
<dd>This method implements the PARAM instruction <b>loc_push</b>.</dd> 
<dt><i>objectName</i> <b>i_loc_pop_discard</b></dt> 
<dd>This method implements the PARAM instruction <b>loc_pop_discard</b>.</dd> 
<dt><i>objectName</i> <b>i_loc_pop_rewind</b></dt> 
<dd>This method implements the PARAM instruction <b>loc_pop_rewind</b>.</dd> 
<dt><i>objectName</i> <b>i:ok_loc_pop_rewind</b></dt> 
<dd>This guarded method, a variant of <b>i_loc_pop_rewind</b>, executes only for &quot;ST == ok&quot;.</dd> 
<dt><i>objectName</i> <b>i_loc_pop_rewind/discard</b></dt> 
<dd>This method is a convenient combination of control flow and the two PARAM instructions <b>loc_pop_rewind</b> and <b>loc_pop_discard</b>. The former is executed for &quot;ST == fail&quot;, the latter for &quot;ST == ok&quot;.</dd> 
<dt><i>objectName</i> <b>i_symbol_restore</b> <i>symbol</i></dt> 
<dd>This method implements the PARAM instruction <b>symbol_restore</b>. <p>The boolean result of the check is returned as the result of the method and can be used with standard Tcl control flow commands.</p> </dd> 
<dt><i>objectName</i> <b>i_symbol_save</b> <i>symbol</i></dt> 
<dd>This method implements the PARAM instruction <b>symbol_save</b>.</dd> 
<dt><i>objectName</i> <b>i_value_clear</b></dt> 
<dd>This method implements the PARAM instruction <b>value_clear</b>.</dd> 
<dt><i>objectName</i> <b>i_value_clear/leaf</b></dt> 
<dd>This method is a convenient combination of control flow and the two PARAM instructions <b>value_clear</b> and <b>value_leaf</b>. The former is executed for &quot;ST == fail&quot;, the latter for &quot;ST == ok&quot;.</dd> 
<dt><i>objectName</i> <b>i_value_clear/reduce</b></dt> 
<dd>This method is a convenient combination of control flow and the two PARAM instructions <b>value_clear</b> and <b>value_reduce</b>. The former is executed for &quot;ST == fail&quot;, the latter for &quot;ST == ok&quot;.</dd> 
<dt><i>objectName</i> <b>i:ok_ast_value_push</b></dt> 
<dd>This method implements a guarded variant of the the PARAM instruction <b>ast_value_push</b>, which executes only for &quot;ST == ok&quot;.</dd> 
<dt><i>objectName</i> <b>i_ast_push</b></dt> 
<dd>This method implements the PARAM instruction <b>ast_push</b>.</dd> 
<dt><i>objectName</i> <b>i_ast_pop_rewind</b></dt> 
<dd>This method implements the PARAM instruction <b>ast_pop_rewind</b>.</dd> 
<dt><i>objectName</i> <b>i:fail_ast_pop_rewind</b></dt> 
<dd>This guarded method, a variant of <b>i_ast_pop_rewind</b>, executes only for &quot;ST == fail&quot;.</dd> 
<dt><i>objectName</i> <b>i_ast_pop_rewind/discard</b></dt> 
<dd>This method is a convenient combination of control flow and the two PARAM instructions <b>ast_pop_rewind</b> and <b>ast_pop_discard</b>. The former is executed for &quot;ST == fail&quot;, the latter for &quot;ST == ok&quot;.</dd> 
<dt><i>objectName</i> <b>i_ast_pop_discard</b></dt> 
<dd>This method implements the PARAM instruction <b>ast_pop_discard</b>.</dd> 
<dt><i>objectName</i> <b>i_ast_pop_discard/rewind</b></dt> 
<dd>This method is a convenient combination of control flow and the two PARAM instructions <b>ast_pop_discard</b> and <b>ast_pop_rewind</b>. The former is executed for &quot;ST == fail&quot;, the latter for &quot;ST == ok&quot;.</dd> 
<dt><i>objectName</i> <b>i:ok_continue</b></dt> 
<dd>This guarded method executes only for &quot;ST == ok&quot;. Then it aborts the current iteration of the innermost loop in the calling Tcl procedure.</dd> 
<dt><i>objectName</i> <b>i:fail_continue</b></dt> 
<dd>This guarded method executes only for &quot;ST == fail&quot;. Then it aborts the current iteration of the innermost loop in the calling Tcl procedure.</dd> 
<dt><i>objectName</i> <b>i:fail_return</b></dt> 
<dd>This guarded method executes only for &quot;ST == fail&quot;. Then it aborts the calling Tcl procedure.</dd> 
<dt><i>objectName</i> <b>i:ok_return</b></dt> 
<dd>This guarded method executes only for &quot;ST == ok&quot;. Then it aborts the calling Tcl procedure.</dd>
</dl>
<p>The next set of methods are <i>super instructions</i>, meaning that each implements a longer sequence of instructions commonly used in parsers. The combinated instructions of the previous set, i.e. those with names matching the pattern &quot;i_*/*&quot;, are actually super instructions as well, albeit with limited scope, handling 2 instructions with their control flow. The upcoming set is much broader in scope, folding as much as six or more PARAM instructions into a single method call.</p>
<p>In this we can see the reasoning behind their use well:</p>
<dl> 
<dt>[1]</dt> 
<dd>By using less instructions the generated parsers become smaller, as the common parts are now truly part of the common runtime, and not explicitly written in the parser's code over and over again.</dd> 
<dt>[2]</dt> 
<dd>Using less instructions additionally reduces the overhead associated with calls into the runtime, i.e. the cost of method dispatch and of setting up the variable context.</dd> 
<dt>[3]</dt> 
<dd>Another effect of the super instructions is that their internals can be optimized as well, especially regarding control flow, and stack use, as the runtime internals are accessible to all instructions folded into the sequence.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:void_state_push</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_loc_push
i_error_clear
i_error_push
</pre> <dl> 
 
<dd>Parsers use it at the beginning of <i>void</i> sequences and choices with a <i>void</i> initial branch.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:void2_state_push</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_loc_push
i_error_clear
i_error_push
</pre> <dl> 
 
<dd>Parsers use it at the beginning of optional and repeated expressions.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:value_state_push</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_ast_push
i_loc_push
i_error_clear
i_error_push
</pre> <dl> 
 
<dd>Parsers use it at the beginning of sequences generating an AST and choices with an initial branch generating an AST.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:void_state_merge</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_error_pop_merge
i_loc_pop_rewind/discard
</pre> <dl> 
 
<dd>Parsers use it at the end of void sequences and choices whose last branch is void.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:void_state_merge_ok</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_error_pop_merge
i_loc_pop_rewind/discard
i_status_ok
</pre> <dl> 
 
<dd>Parsers use it at the end of optional expressions</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:value_state_merge</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_error_pop_merge
i_ast_pop_rewind/discard
i_loc_pop_rewind/discard
</pre> <dl> 
 
<dd>Parsers use it at the end of sequences generating ASTs and choices whose last branch generates an AST</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:value_notahead_start</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_loc_push
i_ast_push
</pre> <dl> 
 
<dd>Parsers use it at the beginning of negative lookahead predicates which generate ASTs.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:void_notahead_exit</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_loc_pop_rewind
i_status_negate
</pre> <dl> 
 
<dd>Parsers use it at the end of void negative lookahead predicates.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:value_notahead_exit</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_ast_pop_discard/rewind
i_loc_pop_rewind
i_status_negate
</pre> <dl> 
 
<dd>Parsers use it at the end of negative lookahead predicates which generate ASTs.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:kleene_abort</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_loc_pop_rewind/discard
i:fail_return
</pre> <dl> 
 
<dd>Parsers use it to stop a positive repetition when its first, required, expression fails.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:kleene_close</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_error_pop_merge
i_loc_pop_rewind/discard
i:fail_status_ok
i:fail_return
</pre> <dl> 
 
<dd>Parsers use it at the end of repetitions.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:voidvoid_branch</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_error_pop_merge
i:ok_loc_pop_discard
i:ok_return
i_loc_rewind
i_error_push
</pre> <dl> 
 
<dd>Parsers use it when transiting between branches of a choice when both are void.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:voidvalue_branch</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_error_pop_merge
i:ok_loc_pop_discard
i:ok_return
i_ast_push
i_loc_rewind
i_error_push
</pre> <dl> 
 
<dd>Parsers use it when transiting between branches of a choice when the failing branch is void, and the next to test generates an AST.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:valuevoid_branch</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_error_pop_merge
i_ast_pop_rewind/discard
i:ok_loc_pop_discard
i:ok_return
i_loc_rewind
i_error_push
</pre> <dl> 
 
<dd>Parsers use it when transiting between branches of a choice when the failing branch generates an AST, and the next to test is void.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:valuevalue_branch</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_error_pop_merge
i_ast_pop_discard
i:ok_loc_pop_discard
i:ok_return
i_ast_rewind
i_loc_rewind
i_error_push
</pre> <dl> 
 
<dd>Parsers use it when transiting between branches of a choice when both generate ASTs.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:voidvoid_part</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_error_pop_merge
i:fail_loc_pop_rewind
i:fail_return
i_error_push
</pre> <dl> 
 
<dd>Parsers use it when transiting between parts of a sequence and both are void.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:voidvalue_part</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_error_pop_merge
i:fail_loc_pop_rewind
i:fail_return
i_ast_push
i_error_push
</pre> <dl> 
 
<dd>Parsers use it when transiting between parts of a sequence and the sucessfully matched part is void, and after it an AST is generated.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:valuevalue_part</b></dt> 
<dd>This method combines</dd>
</dl> <pre>i_error_pop_merge
i:fail_ast_pop_rewind
i:fail_loc_pop_rewind
i:fail_return
i_error_push
</pre> <dl> 
 
<dd>Parsers use it when transiting between parts of a sequence and both parts generate ASTs.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:value_symbol_start</b> <i>symbol</i></dt> 
<dd>This method combines</dd>
</dl> <pre>if/found? i_symbol_restore $symbol
i:found:ok_ast_value_push
i:found_return
i_loc_push
i_ast_push
</pre> <dl> 
 
<dd>Parsers use it at the beginning of a nonterminal symbol generating an AST, whose right-hand side may have generated an AST as well.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:value_void_symbol_start</b> <i>symbol</i></dt> 
<dd>This method combines</dd>
</dl> <pre>if/found? i_symbol_restore $symbol
i:found:ok_ast_value_push
i:found_return
i_loc_push
i_ast_push
</pre> <dl> 
 
<dd>Parsers use it at the beginning of a void nonterminal symbol whose right-hand side may generate an AST.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:void_symbol_start</b> <i>symbol</i></dt> 
<dd>This method combines</dd>
</dl> <pre>if/found? i_symbol_restore $symbol
i:found_return
i_loc_push
i_ast_push
</pre> <dl> 
 
<dd>Parsers use it at the beginning of a nonterminal symbol generating an AST whose right-hand side is void.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:void_void_symbol_start</b> <i>symbol</i></dt> 
<dd>This method combines</dd>
</dl> <pre>if/found? i_symbol_restore $symbol
i:found_return
i_loc_push
</pre> <dl> 
 
<dd>Parsers use it at the beginning of a void nonterminal symbol whose right-hand side is void as well.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:reduce_symbol_end</b> <i>symbol</i></dt> 
<dd>This method combines</dd>
</dl> <pre>i_value_clear/reduce $symbol
i_symbol_save        $symbol
i_error_nonterminal  $symbol
i_ast_pop_rewind
i_loc_pop_discard
i:ok_ast_value_push
</pre> <dl> 
 
<dd>Parsers use it at the end of a non-terminal symbol generating an AST using the AST generated by the right-hand side as child.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:void_leaf_symbol_end</b> <i>symbol</i></dt> 
<dd>This method combines</dd>
</dl> <pre>i_value_clear/leaf  $symbol
i_symbol_save       $symbol
i_error_nonterminal $symbol
i_loc_pop_discard
i:ok_ast_value_push
</pre> <dl> 
 
<dd>Parsers use it at the end of a non-terminal symbol generating an AST whose right-hand side is void.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:value_leaf_symbol_end</b> <i>symbol</i></dt> 
<dd>This method combines</dd>
</dl> <pre>i_value_clear/leaf  $symbol
i_symbol_save       $symbol
i_error_nonterminal $symbol
i_loc_pop_discard
i_ast_pop_rewind
i:ok_ast_value_push
</pre> <dl> 
 
<dd>Parsers use it at the end of a non-terminal symbol generating an AST discarding the AST generated by the right-hand side.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:value_clear_symbol_end</b> <i>symbol</i></dt> 
<dd>This method combines</dd>
</dl> <pre>i_value_clear
i_symbol_save       $symbol
i_error_nonterminal $symbol
i_loc_pop_discard
i_ast_pop_rewind
</pre> <dl> 
 
<dd>Parsers use it at the end of a void non-terminal symbol, discarding the AST generated by the right-hand side.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:void_clear_symbol_end</b> <i>symbol</i></dt> 
<dd>This method combines</dd>
</dl> <pre>i_value_clear
i_symbol_save       $symbol
i_error_nonterminal $symbol
i_loc_pop_discard
</pre> <dl> 
 
<dd>Parsers use it at the end of a void non-terminal symbol with a void right-hand side.</dd>
</dl>
<dl> 
<dt><i>objectName</i> <b>si:next_char</b> <i>tok</i></dt> 
 
<dt><i>objectName</i> <b>si:next_range</b> <i>toks</i> <i>toke</i></dt> 
 
<dt><i>objectName</i> <b>si:next_alnum</b></dt> 
 
<dt><i>objectName</i> <b>si:next_alpha</b></dt> 
 
<dt><i>objectName</i> <b>si:next_ascii</b></dt> 
 
<dt><i>objectName</i> <b>si:next_ddigit</b></dt> 
 
<dt><i>objectName</i> <b>si:next_digit</b></dt> 
 
<dt><i>objectName</i> <b>si:next_graph</b></dt> 
 
<dt><i>objectName</i> <b>si:next_lower</b></dt> 
 
<dt><i>objectName</i> <b>si:next_print</b></dt> 
 
<dt><i>objectName</i> <b>si:next_punct</b></dt> 
 
<dt><i>objectName</i> <b>si:next_space</b></dt> 
 
<dt><i>objectName</i> <b>si:next_upper</b></dt> 
 
<dt><i>objectName</i> <b>si:next_wordchar</b></dt> 
 
<dt><i>objectName</i> <b>si:next_xdigit</b></dt> 
<dd>These methods all combine</dd>
</dl> <pre>i_input_next $msg
i:fail_return
</pre> <dl> 
 
<dd>with the appropriate <b>i_test_xxx</b> instruction. Parsers use them for handling atomic expressions.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
