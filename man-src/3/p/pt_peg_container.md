---
title: "pt_peg_container(3)"
name: "pt_peg_container"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_peg_container/"
description: "pt::peg::container – PEG Storage"
---

<p>pt::peg::container – PEG Storage</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit</p><p>package require pt::peg::container ?1?</p><p>::pt::peg objectName ?=|:=|&lt;--|as|deserialize src?</p><p>objectName destroy</p><p>objectName clear</p><p>objectName importer</p><p>objectName importer object</p><p>objectName exporter</p><p>objectName exporter object</p><p>objectName = source</p><p>objectName --&gt; destination</p><p>objectName serialize ?format?</p><p>objectName deserialize = data ?format?</p><p>objectName deserialize += data ?format?</p><p>objectName start</p><p>objectName start pe</p><p>objectName nonterminals</p><p>objectName modes</p><p>objectName modes dict</p><p>objectName rules</p><p>objectName rules dict</p><p>objectName add ?nt...?</p><p>objectName remove ?nt...?</p><p>objectName exists nt</p><p>objectName rename ntold ntnew</p><p>objectName mode nt</p><p>objectName mode nt mode</p><p>objectName rule nt</p><p>objectName rule nt pe</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides a container class for parsing expression grammars, with each instance storing a single grammar and allowing the user to manipulate and query its definition.</p>
<p>It resides in the Storage section of the Core Layer of Parser Tools, and is one of the three pillars the management of parsing expression grammars resides on.</p>
<p>IMAGE: arch_core_container</p>
<p>The other two pillars are, as shown above</p>
<dl> 
<dt>[1]</dt> 
<dd><i>PEG Import</i>, and</dd> 
<dt>[2]</dt> 
<dd><i>PEG Export</i></dd>
</dl>
<p>Packages related to this are:</p>
<dl> 
<dt><b>pt::rde</b></dt> 
<dd>This package provides an implementation of PARAM, a virtual machine for the parsing of a channel, geared towards the needs of handling PEGs.</dd> 
<dt><b>pt::peg::interp</b></dt> 
<dd>This package implements an interpreter for PEGs on top of the virtual machine provided by <b>pt::peg::rde</b></dd>
</dl> <h3>CLASS API</h3>
<p>The package exports the API described here.</p>
<dl> 
<dt><b>::pt::peg</b> <i>objectName</i> ?<b>=</b>|<b>:=</b>|<b>&lt;--</b>|<b>as</b>|<b>deserialize</b> <i>src</i>?</dt> 
<dd>The command creates a new container object for a parsing expression grammar and returns the fully qualified name of the object command as its result. The API of this object command is described in the section <b>Object API</b>. It may be used to invoke various operations on the object. <p>The new container will be empty if no <i>src</i> is specified. Otherwise it will contain a copy of the grammar contained in the <i>src</i>. All operators except <b>deserialize</b> interpret <i>src</i> as a container object command. The <b>deserialize</b> operator interprets <i>src</i> as the serialization of a parsing expression grammar instead, as specified in section <b>PEG serialization format</b>.</p> <p>An empty grammar has no nonterminal symbols, and the start expression is the empty expression, i.e. epsilon. It is <i>valid</i>, but not <i>useful</i>.</p> </dd>
</dl> <h3>OBJECT API</h3>
<p>All objects created by this package provide the following methods for the manipulation and querying of their contents:</p>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object, releasing all claimed memory, and deleting the associated object command.</dd> 
<dt><i>objectName</i> <b>clear</b></dt> 
<dd>This method resets the object to contain the empty grammar. It does <i>not</i> destroy the object itself.</dd> 
<dt><i>objectName</i> <b>importer</b></dt> 
<dd>This method returns the import manager object currently attached to the container, if any.</dd> 
<dt><i>objectName</i> <b>importer</b> <i>object</i></dt> 
<dd>This method attaches the <i>object</i> as import manager to the container, and returns it as the result of the command. Note that the <i>object</i> is <i>not</i> put into ownership of the container. I.e., destruction of the container will <i>not</i> destroy the <i>object</i>. <p>It is expected that <i>object</i> provides a method named <b>import text</b> which takes a text and a format name, and returns the canonical serialization of the table of contents contained in the text, assuming the given format.</p> </dd> 
<dt><i>objectName</i> <b>exporter</b></dt> 
<dd>This method returns the export manager object currently attached to the container, if any.</dd> 
<dt><i>objectName</i> <b>exporter</b> <i>object</i></dt> 
<dd>This method attaches the <i>object</i> as export manager to the container, and returns it as the result of the command. Note that the <i>object</i> is <i>not</i> put into ownership of the container. I.e., destruction of the container will <i>not</i> destroy the <i>object</i>. <p>It is expected that <i>object</i> provides a method named <b>export object</b> which takes the container and a format name, and returns a text encoding table of contents stored in the container, in the given format. It is further expected that the <i>object</i> will use the container's method <b>serialize</b> to obtain the serialization of the table of contents from which to generate the text.</p> </dd> 
<dt><i>objectName</i> <b>=</b> <i>source</i></dt> 
<dd>This method assigns the contents of the PEG object <i>source</i> to ourselves, overwriting the existing definition. This is the assignment operator for grammars. <p>This operation is in effect equivalent to</p>  </dd>
</dl> <pre>    <i>objectName</i> <b>deserialize =</b> [<i>source</i> <b>serialize</b>]
</pre> <dl> 
<dt><i>objectName</i> <b>--&gt;</b> <i>destination</i></dt> 
<dd>This method assigns our contents to the PEG object <i>destination</i>, overwriting the existing definition. This is the reverse assignment operator for grammars. <p>This operation is in effect equivalent to</p>  </dd>
</dl> <pre>    <i>destination</i> <b>deserialize =</b> [<i>objectName</i> <b>serialize</b>]
</pre> <dl> 
<dt><i>objectName</i> <b>serialize</b> ?<i>format</i>?</dt> 
<dd>This method returns our grammar in some textual form usable for transfer, persistent storage, etc. If no <i>format</i> is not specified the returned result is the canonical serialization of the grammar, as specified in the section <b>PEG serialization format</b>. <p>Otherwise the object will use the attached export manager to convert the data to the specified format. In that case the method will fail with an error if the container has no export manager attached to it.</p> </dd> 
<dt><i>objectName</i> <b>deserialize =</b> <i>data</i> ?<i>format</i>?</dt> 
<dd>This is the complementary method to <b>serialize</b>. It replaces the current definition with the grammar contained in the <i>data</i>. If no <i>format</i> was specified it is assumed to be the regular serialization of a grammar, as specified in the section <b>PEG serialization format</b> <p>Otherwise the object will use the attached import manager to convert the data from the specified format to a serialization it can handle. In that case the method will fail with an error if the container has no import manager attached to it.</p> <p>The result of the method is the empty string.</p> </dd> 
<dt><i>objectName</i> <b>deserialize +=</b> <i>data</i> ?<i>format</i>?</dt> 
<dd>This method behaves like <b>deserialize =</b> in its essentials, except that it merges the grammar in the <i>data</i> to its contents instead of replacing it. The method will fail with an error and leave the grammar unchanged if merging is not possible, i.e. would produce an invalid grammar. <p>The result of the method is the empty string.</p> </dd> 
<dt><i>objectName</i> <b>start</b></dt> 
<dd>This method returns the current start expression of the grammar.</dd> 
<dt><i>objectName</i> <b>start</b> <i>pe</i></dt> 
<dd>This method defines the <i>start expression</i> of the grammar. It replaces the current start expression with the parsing expression <i>pe</i>, and returns the new start expression. <p>The method will fail with an error and leave the grammar unchanged if <i>pe</i> does not contain a valid parsing expression as specified in the section <b>PE serialization format</b>.</p> </dd> 
<dt><i>objectName</i> <b>nonterminals</b></dt> 
<dd>This method returns the set of all nonterminal symbols known to the grammar.</dd> 
<dt><i>objectName</i> <b>modes</b></dt> 
<dd>This method returns a dictionary mapping the set of all nonterminal symbols known to the grammar to their semantic modes.</dd> 
<dt><i>objectName</i> <b>modes</b> <i>dict</i></dt> 
<dd>This method takes a dictionary mapping a set of nonterminal symbols known to the grammar to their semantic modes, and returns the new full mapping of nonterminal symbols to semantic modes. <p>The method will fail with an error if any of the nonterminal symbols in the dictionary is not known to the grammar, or the empty string, i.e. an invalid nonterminal symbol, or if any the chosen <i>mode</i>s is not one of the legal values.</p> </dd> 
<dt><i>objectName</i> <b>rules</b></dt> 
<dd>This method returns a dictionary mapping the set of all nonterminal symbols known to the grammar to their parsing expressions (right-hand sides).</dd> 
<dt><i>objectName</i> <b>rules</b> <i>dict</i></dt> 
<dd>This method takes a dictionary mapping a set of nonterminal symbols known to the grammar to their parsing expressions (right-hand sides), and returns the new full mapping of nonterminal symbols to parsing expressions. <p>The method will fail with an error any of the nonterminal symbols in the dictionary is not known to the grammar, or the empty string, i.e. an invalid nonterminal symbol, or any of the chosen parsing expressions is not a valid parsing expression as specified in the section <b>PE serialization format</b>.</p> </dd> 
<dt><i>objectName</i> <b>add</b> ?<i>nt</i>...?</dt> 
<dd>This method adds the nonterminal symbols <i>nt</i>, etc. to the grammar, and defines default semantic mode and expression for it (<b>value</b> and <b>epsilon</b> respectively). The method returns the empty string as its result. <p>The method will fail with an error and leaves the grammar unchanged if any of the nonterminal symbols are either already defined in our grammar, or are the empty string (an invalid nonterminal symbol).</p> <p>The method does nothing if no symbol was specified as argument.</p> </dd> 
<dt><i>objectName</i> <b>remove</b> ?<i>nt</i>...?</dt> 
<dd>This method removes the named nonterminal symbols <i>nt</i>, etc. from the set of nonterminal symbols known to our grammar. The method returns the empty string as its result. <p>The method will fail with an error and leave the grammar unchanged if any of the nonterminal symbols is not known to the grammar, or is the empty string, i.e. an invalid nonterminal symbol.</p> </dd> 
<dt><i>objectName</i> <b>exists</b> <i>nt</i></dt> 
<dd>This method tests whether the nonterminal symbol <i>nt</i> is known to our grammar or not. The result is a boolean value. It will be set to <b>true</b> if <i>nt</i> is known, and <b>false</b> otherwise. <p>The method will fail with an error if <i>nt</i> is the empty string, i.e. an invalid nonterminal symbol.</p> </dd> 
<dt><i>objectName</i> <b>rename</b> <i>ntold</i> <i>ntnew</i></dt> 
<dd>This method renames the nonterminal symbol <i>ntold</i> to <i>ntnew</i>. The method returns the empty string as its result. <p>The method will fail with an error and leave the grammar unchanged if either <i>ntold</i> is not known to the grammar, or <i>ntnew</i> is already known, or any of them is the empty string, i.e. an invalid nonterminal symbol.</p> </dd> 
<dt><i>objectName</i> <b>mode</b> <i>nt</i></dt> 
<dd>This method returns the current semantic mode for the nonterminal symbol <i>nt</i>. <p>The method will fail with an error if <i>nt</i> is not known to the grammar, or the empty string, i.e. an invalid nonterminal symbol.</p> </dd> 
<dt><i>objectName</i> <b>mode</b> <i>nt</i> <i>mode</i></dt> 
<dd>This mode sets the semantic mode for the nonterminal symbol <i>nt</i>, and returns the new mode. The method will fail with an error if <i>nt</i> is not known to the grammar, or the empty string, i.e. an invalid nonterminal symbol, or the chosen <i>mode</i> is not one of the legal values. <p>The following modes are legal:</p> </dd>
</dl> <dl> 
<dt><b>value</b></dt> 
<dd>The semantic value of the nonterminal symbol is an abstract syntax tree consisting of a single node node for the nonterminal itself, which has the ASTs of the symbol's right hand side as its children.</dd> 
<dt><b>leaf</b></dt> 
<dd>The semantic value of the nonterminal symbol is an abstract syntax tree consisting of a single node node for the nonterminal, without any children. Any ASTs generated by the symbol's right hand side are discarded.</dd> 
<dt><b>void</b></dt> 
<dd>The nonterminal has no semantic value. Any ASTs generated by the symbol's right hand side are discarded (as well).</dd>
</dl> <dl> 
<dt><i>objectName</i> <b>rule</b> <i>nt</i></dt> 
<dd>This method returns the current parsing expression (right-hand side) for the nonterminal symbol <i>nt</i>. <p>The method will fail with an error if <i>nt</i> is not known to the grammar, or the empty string, i.e. an invalid nonterminal symbol.</p> </dd> 
<dt><i>objectName</i> <b>rule</b> <i>nt</i> <i>pe</i></dt> 
<dd>This method set the parsing expression (right-hand side) of the nonterminal <i>nt</i> to <i>pe</i>, and returns the new parsing expression. <p>The method will fail with an error if <i>nt</i> is not known to the grammar, or the empty string, i.e. an invalid nonterminal symbol, or <i>pe</i> does not contain a valid parsing expression as specified in the section <b>PE serialization format</b>.</p> </dd>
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
