---
title: "pt_pegrammar(3)"
name: "pt_pegrammar"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_pegrammar/"
description: "pt::peg – Parsing Expression Grammar Serialization"
---

<p>pt::peg – Parsing Expression Grammar Serialization</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pt::peg ?1.1?</p><p>package require pt::pe</p><p>::pt::peg verify serial ?canonvar?</p><p>::pt::peg verify-as-canonical serial</p><p>::pt::peg canonicalize serial</p><p>::pt::peg print serial</p><p>::pt::peg merge seriala serialb</p><p>::pt::peg equal seriala serialb</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides commands to work with the serializations of parsing expression grammars as managed by the Parser Tools, and specified in section <b>PEG serialization format</b>.</p>
<p>This is a supporting package in the Core Layer of Parser Tools.</p>
<p>IMAGE: arch_core_support</p> <h2>API</h2>
<dl> 
<dt><b>::pt::peg</b> <b>verify</b> <i>serial</i> ?<i>canonvar</i>?</dt> 
<dd>This command verifies that the content of <i>serial</i> is a valid serialization of a parsing expression and will throw an error if that is not the case. The result of the command is the empty string. <p>If the argument <i>canonvar</i> is specified it is interpreted as the name of a variable in the calling context. This variable will be written to if and only if <i>serial</i> is a valid regular serialization. Its value will be a boolean, with <b>True</b> indicating that the serialization is not only valid, but also <i>canonical</i>. <b>False</b> will be written for a valid, but non-canonical serialization.</p> <p>For the specification of serializations see the section <b>PE serialization format</b>.</p> </dd> 
<dt><b>::pt::peg</b> <b>verify-as-canonical</b> <i>serial</i></dt> 
<dd>This command verifies that the content of <i>serial</i> is a valid <i>canonical</i> serialization of a PEG and will throw an error if that is not the case. The result of the command is the empty string. <p>For the specification of canonical serializations see the section <b>PEG serialization format</b>.</p> </dd> 
<dt><b>::pt::peg</b> <b>canonicalize</b> <i>serial</i></dt> 
<dd>This command assumes that the content of <i>serial</i> is a valid <i>regular</i> serialization of a PEG and will throw an error if that is not the case. <p>It will then convert the input into the <i>canonical</i> serialization of the contained PEG and return it as its result. If the input is already canonical it will be returned unchanged.</p> <p>For the specification of regular and canonical serializations see the section <b>PEG serialization format</b>.</p> </dd> 
<dt><b>::pt::peg</b> <b>print</b> <i>serial</i></dt> 
<dd>This command assumes that the argument <i>serial</i> contains a valid serialization of a parsing expression and returns a string containing that PE in a human readable form. <p>The exact format of this form is not specified and cannot be relied on for parsing or other machine-based activities.</p> <p>For the specification of serializations see the section <b>PEG serialization format</b>.</p> </dd> 
<dt><b>::pt::peg</b> <b>merge</b> <i>seriala</i> <i>serialb</i></dt> 
<dd>This command accepts the regular serializations of two grammars and uses them to create their union. The result of the command is the canonical serialization of this unified grammar. <p>A merge errors occurs if for any nonterminal symbol S occuring in both input grammars the two input grammars specify different semantic modes.</p> <p>The semantic mode of each nonterminal symbol S is the semantic mode of S in any of its input grammars. The previous rule made sure that for symbols occuring in both grammars these values are identical.</p> <p>The right-hand side of each nonterminal symbol S occuring in both input grammars is the choice between the right-hand sides of S in the input grammars, with the parsing expression of S in <i>seriala</i> coming first, except if both expressions are identical. In that case the first expression is taken.</p> <p>The right-hand side of each nonterminal symbol S occuring in only one of the input grammars is the right-hand side of S in its input grammar.</p> <p>The start expression of the unified grammar is the choice between the start expressions of the input grammars, with the start expression of <i>seriala</i> coming first, except if both expressions are identical. In that case the first expression is taken</p> </dd> 
<dt><b>::pt::peg</b> <b>equal</b> <i>seriala</i> <i>serialb</i></dt> 
<dd>This command tests the two grammars <i>seriala</i> and <i>serialb</i> for structural equality. The result of the command is a boolean value. It will be set to <b>true</b> if the expressions are identical, and <b>false</b> otherwise. <p>String equality is usable only if we can assume that the two grammars are pure Tcl lists and dictionaries.</p> </dd>
</dl> <h2>PEG SERIALIZATION FORMAT</h2>
<p>Here we specify the format used by the Parser Tools to serialize Parsing Expression Grammars as immutable values for transport, comparison, etc.</p>
<p>We distinguish between <i>regular</i> and <i>canonical</i> serializations. While a PEG may have more than one regular serialization only exactly one of them will be <i>canonical</i>.</p>
<dl> 
<dt>regular serialization</dt> 

</dl> <dl> 
<dt>[1]</dt> 
<dd>The serialization of any PEG is a nested Tcl dictionary.</dd> 
<dt>[2]</dt> 
<dd>This dictionary holds a single key, <b>pt::grammar::peg</b>, and its value. This value holds the contents of the grammar.</dd> 
<dt>[3]</dt> 
<dd>The contents of the grammar are a Tcl dictionary holding the set of nonterminal symbols and the starting expression. The relevant keys and their values are</dd>
</dl> <dl> 
<dt><b>rules</b></dt> 
<dd>The value is a Tcl dictionary whose keys are the names of the nonterminal symbols known to the grammar.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>Each nonterminal symbol may occur only once.</dd> 
<dt>[2]</dt> 
<dd>The empty string is not a legal nonterminal symbol.</dd> 
<dt>[3]</dt> 
<dd>The value for each symbol is a Tcl dictionary itself. The relevant keys and their values in this dictionary are</dd>
</dl> <dl> 
<dt><b>is</b></dt> 
<dd>The value is the serialization of the parsing expression describing the symbols sentennial structure, as specified in the section <b>PE serialization format</b>.</dd> 
<dt><b>mode</b></dt> 
<dd>The value can be one of three values specifying how a parser should handle the semantic value produced by the symbol.</dd>
</dl> <dl> 
<dt><b>value</b></dt> 
<dd>The semantic value of the nonterminal symbol is an abstract syntax tree consisting of a single node node for the nonterminal itself, which has the ASTs of the symbol's right hand side as its children.</dd> 
<dt><b>leaf</b></dt> 
<dd>The semantic value of the nonterminal symbol is an abstract syntax tree consisting of a single node node for the nonterminal, without any children. Any ASTs generated by the symbol's right hand side are discarded.</dd> 
<dt><b>void</b></dt> 
<dd>The nonterminal has no semantic value. Any ASTs generated by the symbol's right hand side are discarded (as well).</dd>
</dl> <dl> 
<dt><b>start</b></dt> 
<dd>The value is the serialization of the start parsing expression of the grammar, as specified in the section <b>PE serialization format</b>.</dd>
</dl> <dl> 
<dt>[4]</dt> 
<dd>The terminal symbols of the grammar are specified implicitly as the set of all terminal symbols used in the start expression and on the RHS of the grammar rules.</dd>
</dl> <dl> 
<dt>canonical serialization</dt> 
<dd>The canonical serialization of a grammar has the format as specified in the previous item, and then additionally satisfies the constraints below, which make it unique among all the possible serializations of this grammar.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The keys found in all the nested Tcl dictionaries are sorted in ascending dictionary order, as generated by Tcl's builtin command <b>lsort -increasing -dict</b>.</dd> 
<dt>[2]</dt> 
<dd>The string representation of the value is the canonical representation of a Tcl dictionary. I.e. it does not contain superfluous whitespace.</dd>
</dl> <h3>EXAMPLE</h3>
<p>Assuming the following PEG for simple mathematical expressions</p>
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
</pre> <p>then its canonical serialization (except for whitespace) is</p>
 <pre>pt::grammar::peg {
    rules {
        AddOp      {is {/ {t -} {t +}}                                                                mode value}
        Digit      {is {/ {t 0} {t 1} {t 2} {t 3} {t 4} {t 5} {t 6} {t 7} {t 8} {t 9}}                mode value}
        Expression {is {x {n Term} {* {x {n AddOp} {n Term}}}}                                        mode value}
        Factor     {is {/ {x {t (} {n Expression} {t )}} {n Number}}                                  mode value}
        MulOp      {is {/ {t *} {t /}}                                                                mode value}
        Number     {is {x {? {n Sign}} {+ {n Digit}}}                                                 mode value}
        Sign       {is {/ {t -} {t +}}                                                                mode value}
        Term       {is {x {n Factor} {* {x {n MulOp} {n Factor}}}}                                    mode value}
    }
    start {n Expression}
}
</pre> <h2>PE SERIALIZATION FORMAT</h2>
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
