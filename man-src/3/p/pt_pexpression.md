---
title: "pt_pexpression(3)"
name: "pt_pexpression"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_pexpression/"
description: "pt::pe – Parsing Expression Serialization"
---

<p>pt::pe – Parsing Expression Serialization</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pt::pe ?1.0.2?</p><p>package require char</p><p>::pt::pe verify serial ?canonvar?</p><p>::pt::pe verify-as-canonical serial</p><p>::pt::pe canonicalize serial</p><p>::pt::pe print serial</p><p>::pt::pe bottomup cmdprefix pe</p><p>cmdprefix pe op arguments</p><p>::pt::pe topdown cmdprefix pe</p><p>::pt::pe equal seriala serialb</p><p>::pt::pe epsilon</p><p>::pt::pe dot</p><p>::pt::pe alnum</p><p>::pt::pe alpha</p><p>::pt::pe ascii</p><p>::pt::pe control</p><p>::pt::pe digit</p><p>::pt::pe graph</p><p>::pt::pe lower</p><p>::pt::pe print</p><p>::pt::pe punct</p><p>::pt::pe space</p><p>::pt::pe upper</p><p>::pt::pe wordchar</p><p>::pt::pe xdigit</p><p>::pt::pe ddigit</p><p>::pt::pe terminal t</p><p>::pt::pe range ta tb</p><p>::pt::pe nonterminal nt</p><p>::pt::pe choice pe...</p><p>::pt::pe sequence pe...</p><p>::pt::pe repeat0 pe</p><p>::pt::pe repeat1 pe</p><p>::pt::pe optional pe</p><p>::pt::pe ahead pe</p><p>::pt::pe notahead pe</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides commands to work with the serializations of parsing expressions as managed by the Parser Tools, and specified in section <b>PE serialization format</b>.</p>
<p>This is a supporting package in the Core Layer of Parser Tools.</p>
<p>IMAGE: arch_core_support</p> <h2>API</h2>
<dl> 
<dt><b>::pt::pe</b> <b>verify</b> <i>serial</i> ?<i>canonvar</i>?</dt> 
<dd>This command verifies that the content of <i>serial</i> is a valid serialization of a parsing expression and will throw an error if that is not the case. The result of the command is the empty string. <p>If the argument <i>canonvar</i> is specified it is interpreted as the name of a variable in the calling context. This variable will be written to if and only if <i>serial</i> is a valid regular serialization. Its value will be a boolean, with <b>True</b> indicating that the serialization is not only valid, but also <i>canonical</i>. <b>False</b> will be written for a valid, but non-canonical serialization.</p> <p>For the specification of serializations see the section <b>PE serialization format</b>.</p> </dd> 
<dt><b>::pt::pe</b> <b>verify-as-canonical</b> <i>serial</i></dt> 
<dd>This command verifies that the content of <i>serial</i> is a valid <i>canonical</i> serialization of a parsing expression and will throw an error if that is not the case. The result of the command is the empty string. <p>For the specification of canonical serializations see the section <b>PE serialization format</b>.</p> </dd> 
<dt><b>::pt::pe</b> <b>canonicalize</b> <i>serial</i></dt> 
<dd>This command assumes that the content of <i>serial</i> is a valid <i>regular</i> serialization of a parsing expression and will throw an error if that is not the case. <p>It will then convert the input into the <i>canonical</i> serialization of this parsing expression and return it as its result. If the input is already canonical it will be returned unchanged.</p> <p>For the specification of regular and canonical serializations see the section <b>PE serialization format</b>.</p> </dd> 
<dt><b>::pt::pe</b> <b>print</b> <i>serial</i></dt> 
<dd>This command assumes that the argument <i>serial</i> contains a valid serialization of a parsing expression and returns a string containing that PE in a human readable form. <p>The exact format of this form is not specified and cannot be relied on for parsing or other machine-based activities.</p> <p>For the specification of serializations see the section <b>PE serialization format</b>.</p> </dd> 
<dt><b>::pt::pe</b> <b>bottomup</b> <i>cmdprefix</i> <i>pe</i></dt> 
<dd>This command walks the parsing expression <i>pe</i> from the bottom up to the root, invoking the command prefix <i>cmdprefix</i> for each partial expression. This implies that the children of a parsing expression PE are handled before PE. <p>The command prefix has the signature</p> </dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <i>pe</i> <i>op</i> <i>arguments</i></dt> 
<dd>I.e. it is invoked with the parsing expression <i>pe</i> the walk is currently at, the <i>op</i>'erator in the <i>pe</i>, and the operator's <i>arguments</i>. <p>The result returned by the command prefix replaces <i>pe</i> in the parsing expression it was a child of, allowing transformations of the expression tree.</p> <p>This also means that for all inner parsing expressions the contents of <i>arguments</i> are the results of the command prefix invoked for the children of this inner parsing expression.</p> </dd>
</dl> <dl> 
<dt><b>::pt::pe</b> <b>topdown</b> <i>cmdprefix</i> <i>pe</i></dt> 
<dd>This command walks the parsing expression <i>pe</i> from the root down to the leaves, invoking the command prefix <i>cmdprefix</i> for each partial expression. This implies that the children of a parsing expression PE are handled after PE. <p>The command prefix has the same signature as for <b>bottomup</b>, see above.</p> <p>The result returned by the command prefix is <i>ignored</i>.</p> </dd> 
<dt><b>::pt::pe</b> <b>equal</b> <i>seriala</i> <i>serialb</i></dt> 
<dd>This command tests the two parsing expressions <i>seriala</i> and <i>serialb</i> for structural equality. The result of the command is a boolean value. It will be set to <b>true</b> if the expressions are identical, and <b>false</b> otherwise. <p>String equality is usable only if we can assume that the two parsing expressions are pure Tcl lists.</p> </dd> 
<dt><b>::pt::pe</b> <b>epsilon</b></dt> 
<dd>This command constructs the atomic parsing expression for epsilon.</dd> 
<dt><b>::pt::pe</b> <b>dot</b></dt> 
<dd>This command constructs the atomic parsing expression for dot.</dd> 
<dt><b>::pt::pe</b> <b>alnum</b></dt> 
<dd>This command constructs the atomic parsing expression for alnum.</dd> 
<dt><b>::pt::pe</b> <b>alpha</b></dt> 
<dd>This command constructs the atomic parsing expression for alpha.</dd> 
<dt><b>::pt::pe</b> <b>ascii</b></dt> 
<dd>This command constructs the atomic parsing expression for ascii.</dd> 
<dt><b>::pt::pe</b> <b>control</b></dt> 
<dd>This command constructs the atomic parsing expression for control.</dd> 
<dt><b>::pt::pe</b> <b>digit</b></dt> 
<dd>This command constructs the atomic parsing expression for digit.</dd> 
<dt><b>::pt::pe</b> <b>graph</b></dt> 
<dd>This command constructs the atomic parsing expression for graph.</dd> 
<dt><b>::pt::pe</b> <b>lower</b></dt> 
<dd>This command constructs the atomic parsing expression for lower.</dd> 
<dt><b>::pt::pe</b> <b>print</b></dt> 
<dd>This command constructs the atomic parsing expression for print.</dd> 
<dt><b>::pt::pe</b> <b>punct</b></dt> 
<dd>This command constructs the atomic parsing expression for punct.</dd> 
<dt><b>::pt::pe</b> <b>space</b></dt> 
<dd>This command constructs the atomic parsing expression for space.</dd> 
<dt><b>::pt::pe</b> <b>upper</b></dt> 
<dd>This command constructs the atomic parsing expression for upper.</dd> 
<dt><b>::pt::pe</b> <b>wordchar</b></dt> 
<dd>This command constructs the atomic parsing expression for wordchar.</dd> 
<dt><b>::pt::pe</b> <b>xdigit</b></dt> 
<dd>This command constructs the atomic parsing expression for xdigit.</dd> 
<dt><b>::pt::pe</b> <b>ddigit</b></dt> 
<dd>This command constructs the atomic parsing expression for ddigit.</dd> 
<dt><b>::pt::pe</b> <b>terminal</b> <i>t</i></dt> 
<dd>This command constructs the atomic parsing expression for the terminal symbol <i>t</i>.</dd> 
<dt><b>::pt::pe</b> <b>range</b> <i>ta</i> <i>tb</i></dt> 
<dd>This command constructs the atomic parsing expression for the range of terminal symbols <i>ta</i> ... <i>tb</i>.</dd> 
<dt><b>::pt::pe</b> <b>nonterminal</b> <i>nt</i></dt> 
<dd>This command constructs the atomic parsing expression for the nonterminal symbol <i>nt</i>.</dd> 
<dt><b>::pt::pe</b> <b>choice</b> <i>pe</i>...</dt> 
<dd>This command constructs the parsing expression representing the ordered or prioritized choice between the argument parsing expressions. The first argument has the highest priority.</dd> 
<dt><b>::pt::pe</b> <b>sequence</b> <i>pe</i>...</dt> 
<dd>This command constructs the parsing expression representing the sequence of the argument parsing expression. The first argument is the first element of the sequence.</dd> 
<dt><b>::pt::pe</b> <b>repeat0</b> <i>pe</i></dt> 
<dd>This command constructs the parsing expression representing the zero or more repetition of the argument parsing expression <i>pe</i>, also known as the kleene closure.</dd> 
<dt><b>::pt::pe</b> <b>repeat1</b> <i>pe</i></dt> 
<dd>This command constructs the parsing expression representing the one or more repetition of the argument parsing expression <i>pe</i>, also known as the positive kleene closure.</dd> 
<dt><b>::pt::pe</b> <b>optional</b> <i>pe</i></dt> 
<dd>This command constructs the parsing expression representing the optionality of the argument parsing expression <i>pe</i>.</dd> 
<dt><b>::pt::pe</b> <b>ahead</b> <i>pe</i></dt> 
<dd>This command constructs the parsing expression representing the positive lookahead of the argument parsing expression <i>pe</i>.</dd> 
<dt><b>::pt::pe</b> <b>notahead</b> <i>pe</i></dt> 
<dd>This command constructs the parsing expression representing the negative lookahead of the argument parsing expression <i>pe</i>.</dd>
</dl> <h2>PE SERIALIZATION FORMAT</h2>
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
