---
title: "me_cpu(3)"
name: "me_cpu"
section: "3"
letter: "m"
url: "/docs/linux/man/3-me_cpu/"
description: "grammar::me::cpu – Virtual machine implementation II for parsing token streams"
---

<p>grammar::me::cpu – Virtual machine implementation II for parsing token streams</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require grammar::me::cpu ?0.3?</p><p>::grammar::me::cpu meName matchcode</p><p>meName option ?arg arg ...?</p><p>meName lc location</p><p>meName tok ?from ?to??</p><p>meName pc state</p><p>meName iseof state</p><p>meName at state</p><p>meName cc state</p><p>meName sv</p><p>meName ok</p><p>meName error</p><p>meName lstk state</p><p>meName astk state</p><p>meName mstk state</p><p>meName estk state</p><p>meName rstk state</p><p>meName nc state</p><p>meName ast</p><p>meName halted</p><p>meName code</p><p>meName eof</p><p>meName put tok lex line col</p><p>meName putstring string lvar cvar</p><p>meName run ?n?</p><p>meName pull nextcmd</p><p>meName reset</p><p>meName destroy</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides an implementation of the ME virtual machine. Please go and read the document <b>grammar::me_intro</b> first if you do not know what a ME virtual machine is.</p>
<p>This implementation provides an object-based API and the machines are not truly tied to Tcl. A C implementation of the same API is quite possible.</p>
<p>Internally the package actually uses the value-based machine manipulation commands as provided by the package <b>grammar::me::cpu::core</b> to perform its duties.</p> <h2>API</h2> <h3>CLASS API</h3>
<p>The package directly provides only a single command for the construction of ME virtual machines.</p>
<dl> 
<dt><b>::grammar::me::cpu</b> <i>meName</i> <i>matchcode</i></dt> 
<dd>The command creates a new ME machine object with an associated global Tcl command whose name is <i>meName</i>. This command may be used to invoke various operations on the machine. It has the following general form:</dd>
</dl> <dl> 
<dt><b>meName</b> <b>option</b> ?<i>arg arg ...</i>?</dt> 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</dd>
</dl> <p>The argument <i>matchcode</i> contains the match instructions the machine has to execute while parsing the input stream. Please read section <b>MATCH CODE REPRESENTATION</b> of the documentation for the package <b>grammar::me::cpu::core</b> for the specification of the structure of this value.</p>
<p>The <i>tokmap</i> argument taken by the implementation provided by the package <b>grammar::me::tcl</b> is here hidden inside of the match instructions and therefore not needed.</p> <h3>OBJECT API</h3>
<p>All ME virtual machine objects created by the class command specified in section <b>CLASS API</b> support the methods listed below.</p>
<p>The machines provided by this package provide methods for operation in both push- and pull-styles. Push-style means that tokens are pushed into the machine state when they arrive, triggering further execution until they are consumed. In other words, this allows the machine to be suspended and resumed at will and an arbitrary number of times, the quasi-parallel operation of several machines, and the operation as part of the event loop.</p>
<dl> 
<dt><i>meName</i> <b>lc</b> <i>location</i></dt> 
<dd>This method converts the location of a token given as offset in the input stream into the associated line number and column index. The result of the command is a 2-element list containing the two values, in the order mentioned in the previous sentence. This allows higher levels to convert the location information found in the error status and the generated AST into more human readable data. <p><i>Note</i> that the command is not able to convert locations which have not been reached by the machine yet. In other words, if the machine has read 7 tokens the command is able to convert the offsets <b>0</b> to <b>6</b>, but nothing beyond that. This also shows that it is not possible to convert offsets which refer to locations before the beginning of the stream.</p> </dd> 
<dt><i>meName</i> <b>tok</b> ?<i>from</i> ?<i>to</i>??</dt> 
<dd>This method returns a Tcl list containing the part of the input stream between the locations <i>from</i> and <i>to</i> (both inclusive). If <i>to</i> is not specified it will default to the value of <i>from</i>. If <i>from</i> is not specified either the whole input stream is returned. <p>Each element of the returned list is a list of four elements, the token, its associated lexeme, line number, and column index, in this order. This command places the same restrictions on its location arguments as the method <b>lc</b>.</p> </dd> 
<dt><i>meName</i> <b>pc</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the current value of the stored program counter.</dd> 
<dt><i>meName</i> <b>iseof</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the current value of the stored eof flag.</dd> 
<dt><i>meName</i> <b>at</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the current location in the input stream.</dd> 
<dt><i>meName</i> <b>cc</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the current token.</dd> 
<dt><i>meName</i> <b>sv</b></dt> 
<dd>This command returns the current semantic value <i>SV</i> stored in the machine. This is an abstract syntax tree as specified in the document <b>grammar::me_ast</b>, section <b>AST VALUES</b>.</dd> 
<dt><i>meName</i> <b>ok</b></dt> 
<dd>This method returns the current match status <i>OK</i>.</dd> 
<dt><i>meName</i> <b>error</b></dt> 
<dd>This method returns the current error status <i>ER</i>.</dd> 
<dt><i>meName</i> <b>lstk</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the location stack.</dd> 
<dt><i>meName</i> <b>astk</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the AST stack.</dd> 
<dt><i>meName</i> <b>mstk</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the AST marker stack.</dd> 
<dt><i>meName</i> <b>estk</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the error stack.</dd> 
<dt><i>meName</i> <b>rstk</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the subroutine return stack.</dd> 
<dt><i>meName</i> <b>nc</b> <i>state</i></dt> 
<dd>This method takes the state value of a ME virtual machine and returns the nonterminal match cache as a dictionary.</dd> 
<dt><i>meName</i> <b>ast</b></dt> 
<dd>This method returns the current top entry of the AST stack <i>AS</i>. This is an abstract syntax tree as specified in the document <b>grammar::me_ast</b>, section <b>AST VALUES</b>.</dd> 
<dt><i>meName</i> <b>halted</b></dt> 
<dd>This method returns a boolean value telling the caller whether the engine has halted execution or not. Halt means that no further matching is possible, and the information retrieved via the other method is final. Attempts to <b>run</b> the engine will be ignored, until a <b>reset</b> is made.</dd> 
<dt><i>meName</i> <b>code</b></dt> 
<dd>This method returns the <i>code</i> information used to construct the object. In other words, the match program executed by the machine.</dd> 
<dt><i>meName</i> <b>eof</b></dt> 
<dd>This method adds an end of file marker to the end of the input stream. This signals the machine that the current contents of the input queue are the final parts of the input and nothing will come after. Attempts to put more characters into the queue will fail.</dd> 
<dt><i>meName</i> <b>put</b> <i>tok</i> <i>lex</i> <i>line</i> <i>col</i></dt> 
<dd>This method adds the token <i>tok</i> to the end of the input stream, with associated lexeme data <i>lex</i> and <i>line</i>/<i>col</i>umn information.</dd> 
<dt><i>meName</i> <b>putstring</b> <i>string</i> <i>lvar</i> <i>cvar</i></dt> 
<dd>This method adds each individual character in the <i>string</i> as a token to the end of the input stream, from first to last. The lexemes will be empty and the line/col information is computed based on the characters encountered and the data in the variables <i>lvar</i> and <i>cvar</i>.</dd> 
<dt><i>meName</i> <b>run</b> ?<i>n</i>?</dt> 
<dd>This methods causes the engine to execute match instructions until either</dd>
</dl> <ul> <li><i>n</i> instructions have been executed, or</li> <li>a halt instruction was executed, or</li> <li>the input queue is empty and the code is asking for more tokens to process.</li>
</ul> <p>If no limit <i>n</i> was set only the last two conditions are checked for.</p>
<dl> 
<dt><i>meName</i> <b>pull</b> <i>nextcmd</i></dt> 
<dd>This method implements pull-style operation of the machine. It causes it to execute match instructions until either a halt instruction is reached, or the command prefix <i>nextcmd</i> ceases to deliver more tokens. <p>The command prefix <i>nextcmd</i> represents the input stream of characters and is invoked by the machine whenever the a new character from the stream is required. The instruction for handling this is <i>ict_advance</i>. The callback has to return either the empty list, or a list of 4 elements containing the token, its lexeme attribute, and its location as line number and column index, in this order. The empty list is the signal that the end of the input stream has been reached. The lexeme attribute is stored in the terminal cache, but otherwise not used by the machine.</p> <p>The end of the input stream for this method does not imply that method <b>eof</b> is called for the machine as a whole. By avoiding this and still asking for an explicit call of the method it is possible to mix push- and pull-style operation during the lifetime of the machine.</p> </dd> 
<dt><i>meName</i> <b>reset</b></dt> 
<dd>This method resets the machine to its initial state, discarding any state it may have.</dd> 
<dt><i>meName</i> <b>destroy</b></dt> 
<dd>This method deletes the object and releases all resurces it claimed.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>grammar_me</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>grammar, parsing, virtual machine</p> <h2>CATEGORY</h2>
<p>Grammars and finite automata</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005-2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
