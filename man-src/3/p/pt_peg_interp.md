---
title: "pt_peg_interp(3)"
name: "pt_peg_interp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_peg_interp/"
description: "pt::peg::interp – Interpreter for parsing expression grammars"
---

<p>pt::peg::interp – Interpreter for parsing expression grammars</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pt::peg::interp ?1.0.2?</p><p>package require pt::rde ?1?</p><p>package require snit</p><p>::pt::peg::interp objectName grammar</p><p>objectName use grammar</p><p>objectName destroy</p><p>objectName parse chan</p><p>objectName parset text</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides a class whose instances are Packrat parsers configurable with a parsing expression grammar. The grammar is executed directly, i.e. interpreted, with the underlying runtime provided by the package <b>pt::rde</b>, basing everything on the PARAM.</p>
<p>Like the supporting runtime this package resides in the Execution section of the Core Layer of Parser Tools.</p>
<p>IMAGE: arch_core_transform</p>
<p>The interpreted grammar is copied from an instance of <b>pt::peg::container</b>, or anything providing the same API, like the container classes created by <b>pt::peg::to::container</b> or the associated export plugin <b>pt::peg::export::container</b>.</p> <h3>CLASS API</h3>
<p>The package exports the API described here.</p>
<dl> 
<dt><b>::pt::peg::interp</b> <i>objectName</i> <i>grammar</i></dt> 
<dd>The command creates a new parser object and returns the fully qualified name of the object command as its result. The API of this object command is described in the section <b>Object API</b>. It may be used to invoke various operations on the object. <p>This new parser is configured for the execution of an empty PEG. To configure the object for any other PEG use the method <b>use</b> of the <b>Object API</b>.</p> </dd>
</dl> <h3>OBJECT API</h3>
<p>All objects created by this package provide the following methods.</p>
<dl> 
<dt><i>objectName</i> <b>use</b> <i>grammar</i></dt> 
<dd>This method configures the grammar interpreter / parser for the execution of the PEG stored in <i>grammar</i>, an object which is API-compatible to instances of <b>pt::peg::container</b>. The parser copies the relevant information of the grammar, and does <i>not</i> take ownership of the object. <p>The information of any previously used grammar is overwritten.</p> <p>The result of the method the empty string.</p> </dd> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the parser instance, releasing all claimed memory and other resources, and deleting the instance command. <p>The result of the command is the empty string.</p> </dd> 
<dt><i>objectName</i> <b>parse</b> <i>chan</i></dt> 
<dd>This method runs the parser using the contents of <i>chan</i> as input (starting at the current location in the channel), until parsing is not possible anymore, either because parsing has completed, or run into a syntax error. <p>Note here that the Parser Tools are based on Tcl 8.5+. In other words, the channel argument is not restricted to files, sockets, etc. We have the full power of <i>reflected channels</i> available.</p> <p>It should also be noted that the parser pulls the characters from the input stream as it needs them. If a parser created by this package has to be operated in a push aka event-driven manner it will be necessary to go to Tcl 8.6+ and use the <b>coroutine::auto</b> to wrap it into a coroutine where <b>read</b> is properly changed for push-operation.</p> <p>Upon successful completion the command returns an abstract syntax tree as its result. This AST is in the form specified in section <b>AST serialization format</b>. As a plain nested Tcl-list it can then be processed with any Tcl commands the user likes, doing transformations, semantic checks, etc. To help in this the package <b>pt::ast</b> provides a set of convenience commands for validation of the tree's basic structure, printing it for debugging, and walking it either from the bottom up, or top down.</p> <p>When encountering a syntax error the command will throw an error instead. This error will be a 4-element Tcl-list, containing, in the order listed below:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The string <b>pt::rde</b> identifying it as parser runtime error.</dd> 
<dt>[2]</dt> 
<dd>The location of the parse error, as character offset from the beginning of the parsed input.</dd> 
<dt>[3]</dt> 
<dd>The location of parse error, now as a 2-element list containing line-number and column in the line.</dd> 
<dt>[4]</dt> 
<dd>A set of atomic parsing expressions indicating encoding the characters and/or nonterminal symbols the parser expected to see at the location of the parse error, but did not get. For the specification of atomic parsing expressions please see the section <b>PE serialization format</b>.</dd>
</dl> <dl> 
<dt><i>objectName</i> <b>parset</b> <i>text</i></dt> 
<dd>This method runs the parser using the string in <i>text</i> as input. In all other ways it behaves like the method <b>parse</b>, shown above.</dd>
</dl> <h2>AST SERIALIZATION FORMAT</h2>
<p>Here we specify the format used by the Parser Tools to serialize Abstract Syntax Trees (ASTs) as immutable values for transport, comparison, etc.</p>
<p>Each node in an AST represents a nonterminal symbol of a grammar, and the range of tokens/characters in the input covered by it. ASTs do not contain terminal symbols, i.e. tokens/characters. These can be recovered from the input given a symbol's location.</p>
<p>We distinguish between <i>regular</i> and <i>canonical</i> serializations. While a tree may have more than one regular serialization only exactly one of them will be <i>canonical</i>.</p>
<dl> 
<dt>Regular serialization</dt> 

</dl> <dl> 
<dt>[1]</dt> 
<dd>The serialization of any AST is the serialization of its root node.</dd> 
<dt>[2]</dt> 
<dd>The serialization of any node is a Tcl list containing at least three elements.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The first element is the name of the nonterminal symbol stored in the node.</dd> 
<dt>[2]</dt> 
<dd>The second and third element are the locations of the first and last token in the token stream the node represents (covers).</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>Locations are provided as non-negative integer offsets from the beginning of the token stream, with the first token found in the stream located at offset 0 (zero).</dd> 
<dt>[2]</dt> 
<dd>The end location has to be equal to or larger than the start location.</dd>
</dl> <dl> 
<dt>[3]</dt> 
<dd>All elements after the first three represent the children of the node, which are themselves nodes. This means that the serializations of nodes without children, i.e. leaf nodes, have exactly three elements. The children are stored in the list with the leftmost child first, and the rightmost child last.</dd>
</dl> <dl> 
<dt>Canonical serialization</dt> 
<dd>The canonical serialization of an abstract syntax tree has the format as specified in the previous item, and then additionally satisfies the constraints below, which make it unique among all the possible serializations of this tree.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The string representation of the value is the canonical representation of a pure Tcl list. I.e. it does not contain superfluous whitespace.</dd>
</dl> <h3>EXAMPLE</h3>
<p>Assuming the parsing expression grammar below</p>
 <pre>PEG calculator (Expression)
    Digit      &lt;- '0'/'1'/'2'/'3'/'4'/'5'/'6'/'7'/'8'/'9'       ;
    Sign       &lt;- '-' / '+'                                     ;
    Number     &lt;- Sign? Digit+                                  ;
    Expression &lt;- Term (AddOp Term)*                            ;
    MulOp      &lt;- '*' / '/'                                     ;
    Term       &lt;- Factor (MulOp Factor)*                        ;
    AddOp      &lt;- '+'/'-'                                       ;
    Factor     &lt;- '(' Expression ')' / Number                   ;
END;
</pre> <p>and the input string</p> <pre> 120+5</pre><p>then a parser should deliver the abstract syntax tree below (except for whitespace)</p> <pre>set ast {Expression 0 4
    {Factor 0 4
        {Term 0 2
            {Number 0 2
                {Digit 0 0}
                {Digit 1 1}
                {Digit 2 2}
            }
        }
        {AddOp 3 3}
        {Term 4 4
            {Number 4 4
                {Digit 4 4}
            }
        }
    }
}
</pre> <p>Or, more graphical</p>
<p>.nf +- Digit 0 0 | 1 | | +- Term 0 2 --- Number 0 2 -+- Digit 1 1 | 2 | | | | +- Digit 2 2 | 0 | | Expression 0 4 --- Factor 0 4 -+----------------------------- AddOp 3 3 | + | | +- Term 4 4 --- Number 4 4 --- Digit 4 4 | 5 .fi</p> <h2>PE SERIALIZATION FORMAT</h2>
<p>Here we specify the format used by the Parser Tools to serialize Parsing Expressions as immutable values for transport, comparison, etc.</p>
<p>We distinguish between <i>regular</i> and <i>canonical</i> serializations. While a parsing expression may have more than one regular serialization only exactly one of them will be <i>canonical</i>.</p>
<dl> 
<dt>Regular serialization</dt> 

</dl> <dl> 
<dt><b>Atomic Parsing Expressions</b></dt> 

</dl> <dl> 
<dt>[1]</dt> 
<dd>The string <b>epsilon</b> is an atomic parsing expression. It matches the empty string.</dd> 
<dt>[2]</dt> 
<dd>The string <b>dot</b> is an atomic parsing expression. It matches any character.</dd> 
<dt>[3]</dt> 
<dd>The string <b>alnum</b> is an atomic parsing expression. It matches any Unicode alphabet or digit character. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[4]</dt> 
<dd>The string <b>alpha</b> is an atomic parsing expression. It matches any Unicode alphabet character. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[5]</dt> 
<dd>The string <b>ascii</b> is an atomic parsing expression. It matches any Unicode character below U0080. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[6]</dt> 
<dd>The string <b>control</b> is an atomic parsing expression. It matches any Unicode control character. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[7]</dt> 
<dd>The string <b>digit</b> is an atomic parsing expression. It matches any Unicode digit character. Note that this includes characters outside of the [0..9] range. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[8]</dt> 
<dd>The string <b>graph</b> is an atomic parsing expression. It matches any Unicode printing character, except for space. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[9]</dt> 
<dd>The string <b>lower</b> is an atomic parsing expression. It matches any Unicode lower-case alphabet character. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[10]</dt> 
<dd>The string <b>print</b> is an atomic parsing expression. It matches any Unicode printing character, including space. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[11]</dt> 
<dd>The string <b>punct</b> is an atomic parsing expression. It matches any Unicode punctuation character. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[12]</dt> 
<dd>The string <b>space</b> is an atomic parsing expression. It matches any Unicode space character. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[13]</dt> 
<dd>The string <b>upper</b> is an atomic parsing expression. It matches any Unicode upper-case alphabet character. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[14]</dt> 
<dd>The string <b>wordchar</b> is an atomic parsing expression. It matches any Unicode word character. This is any alphanumeric character (see alnum), and any connector punctuation characters (e.g. underscore). This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[15]</dt> 
<dd>The string <b>xdigit</b> is an atomic parsing expression. It matches any hexadecimal digit character. This is a custom extension of PEs based on Tcl's builtin command <b>string is</b>.</dd> 
<dt>[16]</dt> 
<dd>The string <b>ddigit</b> is an atomic parsing expression. It matches any decimal digit character. This is a custom extension of PEs based on Tcl's builtin command <b>regexp</b>.</dd> 
<dt>[17]</dt> 
<dd>The expression [list t <b>x</b>] is an atomic parsing expression. It matches the terminal string <b>x</b>.</dd> 
<dt>[18]</dt> 
<dd>The expression [list n <b>A</b>] is an atomic parsing expression. It matches the nonterminal <b>A</b>.</dd>
</dl> <dl> 
<dt><b>Combined Parsing Expressions</b></dt> 

</dl> <dl> 
<dt>[1]</dt> 
<dd>For parsing expressions <b>e1</b>, <b>e2</b>, ... the result of [list / <b>e1</b> <b>e2</b> ... ] is a parsing expression as well. This is the <i>ordered choice</i>, aka <i>prioritized choice</i>.</dd> 
<dt>[2]</dt> 
<dd>For parsing expressions <b>e1</b>, <b>e2</b>, ... the result of [list x <b>e1</b> <b>e2</b> ... ] is a parsing expression as well. This is the <i>sequence</i>.</dd> 
<dt>[3]</dt> 
<dd>For a parsing expression <b>e</b> the result of [list * <b>e</b>] is a parsing expression as well. This is the <i>kleene closure</i>, describing zero or more repetitions.</dd> 
<dt>[4]</dt> 
<dd>For a parsing expression <b>e</b> the result of [list + <b>e</b>] is a parsing expression as well. This is the <i>positive kleene closure</i>, describing one or more repetitions.</dd> 
<dt>[5]</dt> 
<dd>For a parsing expression <b>e</b> the result of [list &amp; <b>e</b>] is a parsing expression as well. This is the <i>and lookahead predicate</i>.</dd> 
<dt>[6]</dt> 
<dd>For a parsing expression <b>e</b> the result of [list ! <b>e</b>] is a parsing expression as well. This is the <i>not lookahead predicate</i>.</dd> 
<dt>[7]</dt> 
<dd>For a parsing expression <b>e</b> the result of [list ? <b>e</b>] is a parsing expression as well. This is the <i>optional input</i>.</dd>
</dl> <dl> 
<dt>Canonical serialization</dt> 
<dd>The canonical serialization of a parsing expression has the format as specified in the previous item, and then additionally satisfies the constraints below, which make it unique among all the possible serializations of this parsing expression.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The string representation of the value is the canonical representation of a pure Tcl list. I.e. it does not contain superfluous whitespace.</dd> 
<dt>[2]</dt> 
<dd>Terminals are <i>not</i> encoded as ranges (where start and end of the range are identical).</dd>
</dl> <h3>EXAMPLE</h3>
<p>Assuming the parsing expression shown on the right-hand side of the rule</p>
 <pre>    Expression &lt;- Term (AddOp Term)*
</pre> <p>then its canonical serialization (except for whitespace) is</p>
 <pre>    {x {n Term} {* {x {n AddOp} {n Term}}}}
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
