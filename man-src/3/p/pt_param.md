---
title: "pt_param(3)"
name: "pt_param"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_param/"
description: "pt::param – PackRat Machine Specification"
---

<p>pt::param – PackRat Machine Specification</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>Welcome to the PackRat Machine (short: <i>PARAM</i>), a virtual machine geared towards the support of recursive descent parsers, especially packrat parsers. Towards this end it has features like the caching and reuse of partial results, the caching of the encountered input, and the ability to backtrack in both input and AST creation.</p>
<p>This document specifies the machine in terms of its architectural state and instruction set.</p> <h2>ARCHITECTURAL STATE</h2>
<p>Any PARAM implementation has to manage at least the following state:</p>
<dl> 
<dt><i>Input</i> (IN)</dt> 
<dd>This is the channel the characters to process are read from. <p>This part of the machine's state is used and modified by the instructions defined in the section <b>Input Handling</b>.</p> </dd> 
<dt><i>Current Character</i> (CC)</dt> 
<dd>The character from the <i>input</i> currently tested against its possible alternatives. <p>This part of the machine's state is used and modified by the instructions defined in the section <b>Character Processing</b>.</p> </dd> 
<dt><i>Current Location</i> (CL)</dt> 
<dd>The location of the <i>current character</i> in the <i>input</i>, as offset relative to the beginning of the input. Character offsets are counted from <b>0</b>. <p>This part of the machine's state is used and modified by the instructions defined in the sections <b>Character Processing</b>, <b>Location Handling</b>, and <b>Nonterminal Execution</b>.</p> </dd> 
<dt><i>Location Stack</i> (LS)</dt> 
<dd>A stack of locations in the <i>input</i>, saved for possible backtracking. <p>This part of the machine's state is used and modified by the instructions defined in the sections <b>Character Processing</b>, <b>Location Handling</b>, and <b>Nonterminal Execution</b>.</p> </dd> 
<dt><i>Status</i> (ST)</dt> 
<dd>The status of the last attempt of testing the <i>input</i>, indicating either success or failure. <p>This part of the machine's state is used and modified by the instructions defined in the sections <b>Status Control</b>, <b>Character Processing</b>, and <b>Nonterminal Execution</b>.</p> </dd> 
<dt><i>Semantic Value</i> (SV)</dt> 
<dd>The current semantic value, either empty, or a node for AST constructed from the input. <p>This part of the machine's state is used and modified by the instructions defined in the sections <b>Value Construction</b>, and <b>AST Construction</b>.</p> </dd> 
<dt><i>AST Reduction Stack</i> (ARS)</dt> 
<dd>The stack of partial ASTs constructed during the processing of nonterminal symbols. <p>This part of the machine's state is used and modified by the instructions defined in the sections <b>Value Construction</b>, and <b>AST Construction</b>.</p> </dd> 
<dt><i>AST Stack</i> (AS)</dt> 
<dd>The stack of reduction stacks, saved for possible backtracking. <p>This part of the machine's state is used and modified by the instructions defined in the sections <b>Value Construction</b>, and <b>AST Construction</b>.</p> </dd> 
<dt><i>Error Status</i> (ER)</dt> 
<dd>The machine's current knowledge of errors. This is either empty, or set to a pair of location in the input and the set of messages for that location. <p><i>Note</i> that this part of the machine's state can be set even if the last test of the <i>current character</i> was successful. For example, the *-operator (matching a sub-expression zero or more times) in a PEG is always successful, even if it encounters a problem further in the input and has to backtrack. Such problems must not be forgotten when continuing the parsing.</p> <p>This part of the machine's state is used and modified by the instructions defined in the sections <b>Error Handling</b>, <b>Character Processing</b>, and <b>Nonterminal Execution</b>.</p> </dd> 
<dt><i>Error Stack</i> (ES)</dt> 
<dd>The stack of error stati, saved for backtracking. This enables the machine to merge current and older error stati when performing backtracking in choices after an failed match. <p>This part of the machine's state is used and modified by the instructions defined in the sections <b>Error Handling</b>, <b>Character Processing</b>, and <b>Nonterminal Execution</b>.</p> </dd> 
<dt><i>Nonterminal Cache</i> (NC)</dt> 
<dd>A cache of machine states keyed by pairs name of nonterminal symbol and location in the input. Each pair (N, L) is associated with a 4-tuple holding the values to use for CL, ST, SV, and ER after the nonterminal N was parsed starting from the location L. It is a performance aid for backtracking parsers, allowing them to avoid an expensive reparsing of complex nonterminal symbols if they have been encountered before at a given location. <p>The key location is where machine started the attempt to match the named nonterminal symbol, and the location in the saved 4-tuple is where machine ended up after the attempt completed, independent of the success of the attempt.</p> <p>This part of the machine's state is used and modified by the instructions defined in the section <b>Nonterminal Execution</b>.</p> </dd> 
<dt><i>Terminal Cache</i> (TC)</dt> 
<dd>A cache of characters read from IN, with their location in IN as pair of line and column, keyed by the location in IN, this time as character offset from the beginning of IN. It is a performance aid for backtracking parsers, allowing them to avoid a possibly expensive rereading of characters from IN, or even enabling backtracking at, i.e. in the case of IN not randomly seekable. <p>This part of the machine's state is used and modified by the instructions defined in the section <b>Input Handling</b>.</p> </dd>
</dl> <h2>INSTRUCTION SET</h2>
<p>With the machine's architectural state specified it is now possible to specify the instruction set operating on that state and to be implemented by any realization of the PARAM. The 37 instructions are grouped roughly by the state they influence and/or query during their execution.</p> <h3>INPUT HANDLING</h3>
<p>The instructions in this section mainly access IN, pulling the characters to process into the machine.</p>
<dl> 
<dt><b>input_next</b> <i>msg</i></dt> 
<dd>This method reads the next character, i.e. the character after CL, from IN. If successful this character becomes CC, CL is advanced by one, ES is cleared, and the operation is recorded as a success in ST. <p>The operation may read the character from IN if the next character is not yet known to TC. If successful the new character is stored in TC, with its location (line, column), and the operation otherwise behaves as specified above. Future reads from the same location, possible due to backtracking, will then be satisfied from TC instead of IN.</p> <p>If, on the other hand, the end of IN was reached, the operation is recorded as failed in ST, CL is left unchanged, and the pair of CL and <i>msg</i> becomes the new ES.</p> </dd>
</dl> <h3>CHARACTER PROCESSING</h3>
<p>The instructions in this section mainly access CC, testing it against character classes, ranges, and individual characters.</p>
<dl> 
<dt><b>test_alnum</b></dt> 
<dd>This instruction implements the special PE operator &quot;alnum&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_alpha</b></dt> 
<dd>This instruction implements the special PE operator &quot;alpha&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_ascii</b></dt> 
<dd>This instruction implements the special PE operator &quot;ascii&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_char</b> <i>char</i></dt> 
<dd>This instruction implements the character matching operator, i.e. it checks if CC is <i>char</i>. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_ddigit</b></dt> 
<dd>This instruction implements the special PE operator &quot;ddigit&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_digit</b></dt> 
<dd>This instruction implements the special PE operator &quot;digit&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_graph</b></dt> 
<dd>This instruction implements the special PE operator &quot;graph&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_lower</b></dt> 
<dd>This instruction implements the special PE operator &quot;lower&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_print</b></dt> 
<dd>This instruction implements the special PE operator &quot;print&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_punct</b></dt> 
<dd>This instruction implements the special PE operator &quot;punct&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_range</b> <i>chars</i> <i>chare</i></dt> 
<dd>This instruction implements the range matching operator, i.e. it checks if CC falls into the interval of characters spanned up by the two characters from <i>chars</i> to <i>chare</i>, both inclusive. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_space</b></dt> 
<dd>This instruction implements the special PE operator &quot;space&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_upper</b></dt> 
<dd>This instruction implements the special PE operator &quot;upper&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_wordchar</b></dt> 
<dd>This instruction implements the special PE operator &quot;wordchar&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd> 
<dt><b>test_xdigit</b></dt> 
<dd>This instruction implements the special PE operator &quot;xdigit&quot;, which checks if CC falls into the character class of the same name, or not. <p>Success and failure of the test are both recorded directly in ST. Success further clears ES, wheras failure sets the pair of CL and expected input (encoded as a leaf parsing expression) as the new ES and then rewinds CL by one character, preparing the machine for another parse attempt by a possible alternative.</p> </dd>
</dl> <h3>ERROR HANDLING</h3>
<p>The instructions in this section mainly access ER and ES.</p>
<dl> 
<dt><b>error_clear</b></dt> 
<dd>This instruction clears ER.</dd> 
<dt><b>error_push</b></dt> 
<dd>This instruction makes a copy of ER and pushes it on ES.</dd> 
<dt><b>error_pop_merge</b></dt> 
<dd>This instruction takes the topmost entry of ES and merges the error status it contains with ES, making the result the new ES. <p>The merge is governed by four rules, with the merge result</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>Empty if both states are empty.</dd> 
<dt>[2]</dt> 
<dd>The non-empty state if only one of the two states is non-empty.</dd> 
<dt>[3]</dt> 
<dd>The state with the larger location, if the two states specify different locations.</dd> 
<dt>[4]</dt> 
<dd>The pair of the location shared by the two states, and the set-union of their messages for states at the same location.</dd>
</dl> <dl> 
<dt><b>error_nonterminal</b> <i>symbol</i></dt> 
<dd>This is a guarded instruction. It does nothing if either ES is empty, or if the location in ES is not just past the last location saved in LS. Otherwise it sets the pair of that location and the nonterminal <i>symbol</i> as the new ES. <p><i>Note</i>: In the above &quot;just past&quot; means &quot;that location plus one&quot;, or also &quot;the location of the next character after that location&quot;.</p> </dd>
</dl> <h3>STATUS CONTROL</h3>
<p>The instructions in this section directly manipulate ST.</p>
<dl> 
<dt><b>status_ok</b></dt> 
<dd>This instruction sets ST to <b>true</b>, recording a success.</dd> 
<dt><b>status_fail</b></dt> 
<dd>This instruction sets ST to <b>false</b>, recording a failure.</dd> 
<dt><b>status_negate</b></dt> 
<dd>This instruction negates ST, turning a failure into a success and vice versa.</dd>
</dl> <h3>LOCATION HANDLING</h3>
<p>The instructions in this section access CL and LS.</p>
<dl> 
<dt><b>loc_push</b></dt> 
<dd>This instruction makes a copy of CL and pushes it on LS.</dd> 
<dt><b>loc_pop_discard</b></dt> 
<dd>This instructions pops the last saved location from LS.</dd> 
<dt><b>loc_pop_rewind</b></dt> 
<dd>This instruction pops the last saved location from LS and restores it as CL.</dd>
</dl> <h3>NONTERMINAL EXECUTION</h3>
<p>The instructions in this section access and manipulate NC.</p>
<dl> 
<dt><b>symbol_restore</b> <i>symbol</i></dt> 
<dd>This instruction checks if NC contains data for the nonterminal <i>symbol</i> at CL, or not. The result of the instruction is a boolean flag, with <b>True</b> indicating that data was found in the cache. In that case the instruction has further updated the architectural state of the machine with the cached information, namely CL, ST, ER, and SV. <p>The method with which the instruction's result is transformed into control flow is left undefined and the responsibility of the implementation.</p> </dd> 
<dt><b>symbol_save</b> <i>symbol</i></dt> 
<dd>This instructions saves the current settings of CL, ST, ER, and SV in NC, using the pair of nonterminal <i>symbol</i> and the last location saved in LS as key.</dd>
</dl> <h3>VALUE CONSTRUCTION</h3>
<p>The instructions in this section manipulate SV.</p>
<dl> 
<dt><b>value_clear</b></dt> 
<dd>This instruction clears SV.</dd> 
<dt><b>value_leaf</b> <i>symbol</i></dt> 
<dd>This instruction constructs an AST node for <i>symbol</i> covering the range of IN from one character after the last location saved on LS to CL and stores it in SV. ...</dd> 
<dt><b>value_reduce</b> <i>symbol</i></dt> 
<dd>This instruction generally behaves like <b>value_nonterminal_leaf</b>, except that it takes all AST nodes on ARS, if any, and makes them the children of the new node, with the last node saved on ARS becoming the right-most / last child. Note that ARS is not modfied by this operation.</dd>
</dl> <h3>AST CONSTRUCTION</h3>
<p>The instructions in this section manipulate ARS and AS.</p>
<dl> 
<dt><b>ast_value_push</b></dt> 
<dd>This instruction makes a copy of SV and pushes it on ARS.</dd> 
<dt><b>ast_push</b></dt> 
<dd>This instruction pushes the current state of ARS on AS and then clears ARS.</dd> 
<dt><b>ast_pop_rewind</b></dt> 
<dd>This instruction pops the last entry saved on AS and restores it as the new state of ARS.</dd> 
<dt><b>ast_pop_discard</b></dt> 
<dd>This instruction pops the last entry saved on AS.</dd>
</dl> <h3>CONTROL FLOW</h3>
<p>Normally this section would contain the specifications of the control flow instructions of the PARAM, i.e. (un)conditional jumps and the like. However, this part of the PARAM is intentionally left unspecified. This allows the implementations to freely choose how to implement control flow.</p>
<p>The implementation of this machine in Parser Tools, i.e the package <b>pt::rde</b>, is not only coded in Tcl, but also relies on Tcl commands to provide it with control flow (instructions).</p> <h2>INTERACTION OF THE INSTRUCTIONS WITH THE ARCHITECTURAL STATE</h2> <pre>Instruction		Inputs				Outputs
======================= =======================		====================
ast_pop_discard		AS			-&gt;	AS
ast_pop_rewind		AS			-&gt;	AS, ARS
ast_push		ARS, AS			-&gt;	AS
ast_value_push		SV, ARS			-&gt;	ARS
======================= =======================		====================
error_clear		-			-&gt;	ER
error_nonterminal sym	ER, LS			-&gt;	ER
error_pop_merge   	ES, ER			-&gt;	ER
error_push		ES, ER			-&gt;	ES
======================= =======================		====================
input_next msg		IN			-&gt;	TC, CL, CC, ST, ER
======================= =======================		====================
loc_pop_discard		LS			-&gt;	LS
loc_pop_rewind		LS			-&gt;	LS, CL
loc_push		CL, LS			-&gt;	LS
======================= =======================		====================
status_fail		-			-&gt;	ST
status_negate		ST			-&gt;	ST
status_ok		-			-&gt;	ST
======================= =======================		====================
symbol_restore sym	NC			-&gt;	CL, ST, ER, SV
symbol_save    sym	CL, ST, ER, SV LS	-&gt;	NC
======================= =======================		====================
test_alnum  		CC			-&gt;	ST, ER
test_alpha		CC			-&gt;	ST, ER
test_ascii		CC			-&gt;	ST, ER
test_char char		CC			-&gt;	ST, ER
test_ddigit		CC			-&gt;	ST, ER
test_digit		CC			-&gt;	ST, ER
test_graph		CC			-&gt;	ST, ER
test_lower		CC			-&gt;	ST, ER
test_print		CC			-&gt;	ST, ER
test_punct		CC			-&gt;	ST, ER
test_range chars chare	CC			-&gt;	ST, ER
test_space		CC			-&gt;	ST, ER
test_upper		CC			-&gt;	ST, ER
test_wordchar		CC			-&gt;	ST, ER
test_xdigit		CC			-&gt;	ST, ER
======================= =======================		====================
value_clear		-			-&gt;	SV
value_leaf symbol	LS, CL			-&gt;	SV
value_reduce symbol	ARS, LS, CL		-&gt;	SV
======================= =======================		====================
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer, virtual machine</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
