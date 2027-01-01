---
title: "dacceptor(3)"
name: "dacceptor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dacceptor/"
description: "grammar::fa::dacceptor – Create and use deterministic acceptors"
---

<p>grammar::fa::dacceptor – Create and use deterministic acceptors</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit</p><p>package require struct::set</p><p>package require grammar::fa::dacceptor ?0.1.2?</p><p>::grammar::fa::dacceptor daName fa ?-any any?</p><p>daName option ?arg arg ...?</p><p>daName destroy</p><p>daName accept? symbols</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class for acceptors constructed from deterministic <i>finite automatons</i> (DFA). Acceptors are objects which can be given a string of symbols and tell if the DFA they are constructed from would <i>accept</i> that string. For the actual creation of the DFAs the acceptors are based on we have the packages <b>grammar::fa</b> and <b>grammar::fa::op</b>.</p> <h2>API</h2>
<p>The package exports the API described here.</p>
<dl> 
<dt><b>::grammar::fa::dacceptor</b> <i>daName</i> <i>fa</i> ?<b>-any</b> <i>any</i>?</dt> 
<dd>Creates a new deterministic acceptor with an associated global Tcl command whose name is <i>daName</i>. This command may be used to invoke various operations on the acceptor. It has the following general form:</dd>
</dl> <dl> 
<dt><b>daName</b> <i>option</i> ?<i>arg arg ...</i>?</dt> 
<dd><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. See section <b>ACCEPTOR METHODS</b> for more explanations. <p>The acceptor will be based on the deterministic finite automaton stored in the object <i>fa</i>. It will keep a copy of the relevant data of the FA in its own storage, in a form easy to use for its purposes. This also means that changes made to the <i>fa</i> after the construction of the acceptor <i>will not</i> influence the acceptor.</p> <p>If <i>any</i> has been specified, then the acceptor will convert all symbols in the input which are unknown to the base FA to that symbol before proceeding with the processing.</p> </dd>
</dl> <h2>ACCEPTOR METHODS</h2>
<p>All acceptors provide the following methods for their manipulation:</p>
<dl> 
<dt><i>daName</i> <b>destroy</b></dt> 
<dd>Destroys the automaton, including its storage space and associated command.</dd> 
<dt><i>daName</i> <b>accept?</b> <i>symbols</i></dt> 
<dd>Takes the list of <i>symbols</i> and checks if the FA the acceptor is based on would accept it. The result is a boolean value. <b>True</b> is returned if the symbols are accepted, and <b>False</b> otherwise. Note that bogus symbols in the input are either translated to the <i>any</i> symbol (if specified), or cause the acceptance test to simply fail. No errors will be thrown. The method will process only just that prefix of the input which is enough to fully determine (non-)acceptance.</dd>
</dl>  <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>grammar_fa</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>acceptance, acceptor, automaton, finite automaton, grammar, parsing, regular expression, regular grammar, regular languages, state, transducer</p> <h2>CATEGORY</h2>
<p>Grammars and finite automata</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
