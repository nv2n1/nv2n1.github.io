---
title: "me_cpucore(3)"
name: "me_cpucore"
section: "3"
letter: "m"
url: "/docs/linux/man/3-me_cpucore/"
description: "grammar::me::cpu::core – ME virtual machine state manipulation"
---

<p>grammar::me::cpu::core – ME virtual machine state manipulation</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require grammar::me::cpu::core ?0.4?</p><p>::grammar::me::cpu::core disasm asm</p><p>::grammar::me::cpu::core asm asm</p><p>::grammar::me::cpu::core new asm</p><p>::grammar::me::cpu::core lc state location</p><p>::grammar::me::cpu::core tok state ?from ?to??</p><p>::grammar::me::cpu::core pc state</p><p>::grammar::me::cpu::core iseof state</p><p>::grammar::me::cpu::core at state</p><p>::grammar::me::cpu::core cc state</p><p>::grammar::me::cpu::core sv state</p><p>::grammar::me::cpu::core ok state</p><p>::grammar::me::cpu::core error state</p><p>::grammar::me::cpu::core lstk state</p><p>::grammar::me::cpu::core astk state</p><p>::grammar::me::cpu::core mstk state</p><p>::grammar::me::cpu::core estk state</p><p>::grammar::me::cpu::core rstk state</p><p>::grammar::me::cpu::core nc state</p><p>::grammar::me::cpu::core ast state</p><p>::grammar::me::cpu::core halted state</p><p>::grammar::me::cpu::core code state</p><p>::grammar::me::cpu::core eof statevar</p><p>::grammar::me::cpu::core put statevar tok lex line col</p><p>::grammar::me::cpu::core run statevar ?n?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides an implementation of the ME virtual machine. Please go and read the document <b>grammar::me_intro</b> first if you do not know what a ME virtual machine is.</p>
<p>This implementation represents each ME virtual machine as a Tcl value and provides commands to manipulate and query such values to show the effects of executing instructions, adding tokens, retrieving state, etc.</p>
<p>The values fully follow the paradigm of Tcl that every value is a string and while also allowing C implementations for a proper Tcl_ObjType to keep all the important data in native data structures. Because of the latter it is recommended to access the state values <i>only</i> through the commands of this package to ensure that internal representation is not shimmered away.</p>
<p>The actual structure used by all state values is described in section <b>CPU STATE</b>.</p> <h2>API</h2>
<p>The package directly provides only a single command, and all the functionality is made available through its methods.</p>
<dl> 
<dt><b>::grammar::me::cpu::core</b> <b>disasm</b> <i>asm</i></dt> 
<dd>This method returns a list containing a disassembly of the match instructions in <i>asm</i>. The format of <i>asm</i> is specified in the section <b>MATCH PROGRAM REPRESENTATION</b>. <p>Each element of the result contains instruction label, instruction name, and the instruction arguments, in this order. The label can be the empty string. Jump destinations are shown as labels, strings and tokens unencoded. Token names are prefixed with their numeric id, if, and only if a tokmap is defined. The two components are separated by a colon.</p> </dd> 
<dt><b>::grammar::me::cpu::core</b> <b>asm</b> <i>asm</i></dt> 
<dd>This method returns code in the format as specified in section <b>MATCH PROGRAM REPRESENTATION</b> generated from ME assembly code <i>asm</i>, which is in the format as returned by the method <b>disasm</b>.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>new</b> <i>asm</i></dt> 
<dd>This method creates state value for a ME virtual machine in its initial state and returns it as its result. <p>The argument <i>matchcode</i> contains a Tcl representation of the match instructions the machine has to execute while parsing the input stream. Its format is specified in the section <b>MATCH PROGRAM REPRESENTATION</b>.</p> <p>The <i>tokmap</i> argument taken by the implementation provided by the package <b>grammar::me::tcl</b> is here hidden inside of the match instructions and therefore not needed.</p> </dd> 
<dt><b>::grammar::me::cpu::core</b> <b>lc</b> <i>state</i> <i>location</i></dt> 
<dd>This method takes the state value of a ME virtual machine and uses it to convert a location in the input stream (as offset) into a line number and column index. The result of the method is a 2-element list containing the two pieces in the order mentioned in the previous sentence. <p><i>Note</i> that the method cannot convert locations which the machine has not yet read from the input stream. In other words, if the machine has read 7 characters so far it is possible to convert the offsets <b>0</b> to <b>6</b>, but nothing beyond that. This also shows that it is not possible to convert offsets which refer to locations before the beginning of the stream.</p> <p>This utility allows higher levels to convert the location offsets found in the error status and the AST into more human readable data.</p> </dd> 
<dt><b>::grammar::me::cpu::core</b> <b>tok</b> <i>state</i> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>This method takes the state value of a ME virtual machine and returns a Tcl list containing the part of the input stream between the locations <i>from</i> and <i>to</i> (both inclusive). If <i>to</i> is not specified it will default to the value of <i>from</i>. If <i>from</i> is not specified either the whole input stream is returned. <p>This method places the same restrictions on its location arguments as the method <b>lc</b>.</p> </dd> 
<dt><b>::grammar::me::cpu::core</b> <b>pc</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the current value of the stored program counter.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>iseof</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the current value of the stored eof flag.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>at</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the current location in the input stream.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>cc</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the current token.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>sv</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the current semantic value stored in it. This is an abstract syntax tree as specified in the document <b>grammar::me_ast</b>, section <b>AST VALUES</b>.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>ok</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the match status stored in it.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>error</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the current error status stored in it.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>lstk</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the location stack.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>astk</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the AST stack.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>mstk</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the AST marker stack.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>estk</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the error stack.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>rstk</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the subroutine return stack.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>nc</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the nonterminal match cache as a dictionary.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>ast</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the abstract syntax tree currently at the top of the AST stack stored in it. This is an abstract syntax tree as specified in the document <b>grammar::me_ast</b>, section <b>AST VALUES</b>.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>halted</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the current halt status stored in it, i.e. if the machine has stopped or not.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>code</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the code stored in it, i.e. the instructions executed by the machine.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>eof</b> <i>statevar</i></dt> 
<dd>This method takes the state value of a ME virtual machine as stored in the variable named by <i>statevar</i> and modifies it so that the eof flag inside is set. This signals to the machine that whatever token are in the input queue are the last to be processed. There will be no more.</dd> 
<dt><b>::grammar::me::cpu::core</b> <b>put</b> <i>statevar</i> <i>tok</i> <i>lex</i> <i>line</i> <i>col</i></dt> 
<dd>This method takes the state value of a ME virtual machine as stored in the variable named by <i>statevar</i> and modifies it so that the token <i>tok</i> is added to the end of the input queue, with associated lexeme data <i>lex</i> and <i>line</i>/<i>col</i>umn information. <p>The operation will fail with an error if the eof flag of the machine has been set through the method <b>eof</b>.</p> </dd> 
<dt><b>::grammar::me::cpu::core</b> <b>run</b> <i>statevar</i> ?<i>n</i>?</dt> 
<dd>This method takes the state value of a ME virtual machine as stored in the variable named by <i>statevar</i>, executes a number of instructions and stores the state resulting from their modifications back into the variable. <p>The execution loop will run until either</p> </dd>
</dl> <ul> <li><i>n</i> instructions have been executed, or</li> <li>a halt instruction was executed, or</li> <li>the input queue is empty and the code is asking for more tokens to process.</li>
</ul> <p>If no limit <i>n</i> was set only the last two conditions are checked for.</p> <h3>MATCH PROGRAM REPRESENTATION</h3>
<p>A match program is represented by nested Tcl list. The first element, <i>asm</i>, is a list of integer numbers, the instructions to execute, and their arguments. The second element, <i>pool</i>, is a list of strings, referenced by the instructions, for error messages, token names, etc. The third element, <i>tokmap</i>, provides ordering information for the tokens, mapping their names to their numerical rank. This element can be empty, forcing lexicographic comparison when matching ranges.</p>
<p>All ME instructions are encoded as integer numbers, with the mapping given below. A number of the instructions, those which handle error messages, have been given an additional argument to supply that message explicitly instead of having it constructed from token names, etc. This allows the machine state to store only the message ids instead of the full strings.</p>
<p>Jump destination arguments are absolute indices into the <i>asm</i> element, refering to the instruction to jump to. Any string arguments are absolute indices into the <i>pool</i> element. Tokens, characters, messages, and token (actually character) classes to match are coded as references into the <i>pool</i> as well.</p>
<dl> 
<dt>[1]</dt> 
<dd>&quot;<b>ict_advance</b> <i>message</i>&quot;</dd> 
<dt>[2]</dt> 
<dd>&quot;<b>ict_match_token</b> <i>tok</i> <i>message</i>&quot;</dd> 
<dt>[3]</dt> 
<dd>&quot;<b>ict_match_tokrange</b> <i>tokbegin</i> <i>tokend</i> <i>message</i>&quot;</dd> 
<dt>[4]</dt> 
<dd>&quot;<b>ict_match_tokclass</b> <i>code</i> <i>message</i>&quot;</dd> 
<dt>[5]</dt> 
<dd>&quot;<b>inc_restore</b> <i>branchlabel</i> <i>nt</i>&quot;</dd> 
<dt>[6]</dt> 
<dd>&quot;<b>inc_save</b> <i>nt</i>&quot;</dd> 
<dt>[7]</dt> 
<dd>&quot;<b>icf_ntcall</b> <i>branchlabel</i>&quot;</dd> 
<dt>[8]</dt> 
<dd>&quot;<b>icf_ntreturn</b>&quot;</dd> 
<dt>[9]</dt> 
<dd>&quot;<b>iok_ok</b>&quot;</dd> 
<dt>[10]</dt> 
<dd>&quot;<b>iok_fail</b>&quot;</dd> 
<dt>[11]</dt> 
<dd>&quot;<b>iok_negate</b>&quot;</dd> 
<dt>[12]</dt> 
<dd>&quot;<b>icf_jalways</b> <i>branchlabel</i>&quot;</dd> 
<dt>[13]</dt> 
<dd>&quot;<b>icf_jok</b> <i>branchlabel</i>&quot;</dd> 
<dt>[14]</dt> 
<dd>&quot;<b>icf_jfail</b> <i>branchlabel</i>&quot;</dd> 
<dt>[15]</dt> 
<dd>&quot;<b>icf_halt</b>&quot;</dd> 
<dt>[16]</dt> 
<dd>&quot;<b>icl_push</b>&quot;</dd> 
<dt>[17]</dt> 
<dd>&quot;<b>icl_rewind</b>&quot;</dd> 
<dt>[18]</dt> 
<dd>&quot;<b>icl_pop</b>&quot;</dd> 
<dt>[19]</dt> 
<dd>&quot;<b>ier_push</b>&quot;</dd> 
<dt>[20]</dt> 
<dd>&quot;<b>ier_clear</b>&quot;</dd> 
<dt>[21]</dt> 
<dd>&quot;<b>ier_nonterminal</b> <i>message</i>&quot;</dd> 
<dt>[22]</dt> 
<dd>&quot;<b>ier_merge</b>&quot;</dd> 
<dt>[23]</dt> 
<dd>&quot;<b>isv_clear</b>&quot;</dd> 
<dt>[24]</dt> 
<dd>&quot;<b>isv_terminal</b>&quot;</dd> 
<dt>[25]</dt> 
<dd>&quot;<b>isv_nonterminal_leaf</b> <i>nt</i>&quot;</dd> 
<dt>[26]</dt> 
<dd>&quot;<b>isv_nonterminal_range</b> <i>nt</i>&quot;</dd> 
<dt>[27]</dt> 
<dd>&quot;<b>isv_nonterminal_reduce</b> <i>nt</i>&quot;</dd> 
<dt>[28]</dt> 
<dd>&quot;<b>ias_push</b>&quot;</dd> 
<dt>[29]</dt> 
<dd>&quot;<b>ias_mark</b>&quot;</dd> 
<dt>[30]</dt> 
<dd>&quot;<b>ias_mrewind</b>&quot;</dd> 
<dt>[31]</dt> 
<dd>&quot;<b>ias_mpop</b>&quot;</dd>
</dl> <h2>CPU STATE</h2>
<p>A state value is a list containing the following elements, in the order listed below:</p>
<dl> 
<dt>[1]</dt> 
<dd><i>code</i>: Match instructions, see <b>MATCH PROGRAM REPRESENTATION</b>.</dd> 
<dt>[2]</dt> 
<dd><i>pc</i>: Program counter, <i>int</i>.</dd> 
<dt>[3]</dt> 
<dd><i>halt</i>: Halt flag, <i>boolean</i>.</dd> 
<dt>[4]</dt> 
<dd><i>eof</i>: Eof flag, <i>boolean</i></dd> 
<dt>[5]</dt> 
<dd><i>tc</i>: Terminal cache, and input queue. Structure see below.</dd> 
<dt>[6]</dt> 
<dd><i>cl</i>: Current location, <i>int</i>.</dd> 
<dt>[7]</dt> 
<dd><i>ct</i>: Current token, <i>string</i>.</dd> 
<dt>[8]</dt> 
<dd><i>ok</i>: Match status, <i>boolean</i>.</dd> 
<dt>[9]</dt> 
<dd><i>sv</i>: Semantic value, <i>list</i>.</dd> 
<dt>[10]</dt> 
<dd><i>er</i>: Error status, <i>list</i>.</dd> 
<dt>[11]</dt> 
<dd><i>ls</i>: Location stack, <i>list</i>.</dd> 
<dt>[12]</dt> 
<dd><i>as</i>: AST stack, <i>list</i>.</dd> 
<dt>[13]</dt> 
<dd><i>ms</i>: AST marker stack, <i>list</i>.</dd> 
<dt>[14]</dt> 
<dd><i>es</i>: Error stack, <i>list</i>.</dd> 
<dt>[15]</dt> 
<dd><i>rs</i>: Return stack, <i>list</i>.</dd> 
<dt>[16]</dt> 
<dd><i>nc</i>: Nonterminal cache, <i>dictionary</i>.</dd>
</dl>
<p><i>tc</i>, the input queue of tokens waiting for processing and the terminal cache containing the tokens already processing are one unified data structure simply holding all tokens and their information, with the current location separating that which has been processed from that which is waiting. Each element of the queue/cache is a list containing the token, its lexeme information, line number, and column index, in this order.</p>
<p>All stacks have their top element aat the end, i.e. pushing an item is equivalent to appending to the list representing the stack, and popping it removes the last element.</p>
<p><i>er</i>, the error status is either empty or a list of two elements, a location in the input, and a list of messages, encoded as references into the <i>pool</i> element of the <i>code</i>.</p>
<p><i>nc</i>, the nonterminal cache is keyed by nonterminal name and location, each value a four-element list containing current location, match status, semantic value, and error status, in this order.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>grammar_me</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>grammar, parsing, virtual machine</p> <h2>CATEGORY</h2>
<p>Grammars and finite automata</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005-2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
