---
title: "pt_peg_import(3)"
name: "pt_peg_import"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_peg_import/"
description: "pt::peg::import – PEG Import"
---

<p>pt::peg::import – PEG Import</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require Tcl 8.5 9</p><p>package require snit</p><p>package require fileutil::paths</p><p>package require pt::peg</p><p>package require pluginmgr</p><p>package require pt::peg::import ?1.0.2?</p><p>::pt::peg::import objectName</p><p>objectName method ?arg arg ...?</p><p>objectName destroy</p><p>objectName import text text ?format?</p><p>objectName import file path ?format?</p><p>objectName import object text object text ?format?</p><p>objectName import object file object path ?format?</p><p>objectName includes</p><p>objectName include add path</p><p>objectName include remove path</p><p>objectName include clear</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides a manager for parsing expression grammars, with each instance handling a set of plugins for the import of them from other formats, i.e. their conversion from, for example <i>peg</i>, <i>container</i>, <i>json</i>, etc.</p>
<p>It resides in the Import section of the Core Layer of Parser Tools, and is one of the three pillars the management of parsing expression grammars resides on.</p>
<p>IMAGE: arch_core_import</p>
<p>The other two pillars are, as shown above</p>
<dl> 
<dt>[1]</dt> 
<dd><i>PEG Export</i>, and</dd> 
<dt>[2]</dt> 
<dd><i>PEG Storage</i></dd>
</dl>
<p>For information about the data structure which is the major output of the manager objects provided by this package see the section <b>PEG serialization format</b>.</p>
<p>The plugin system of our class is based on the package <b>pluginmgr</b>, and configured to look for plugins using</p>
<dl> 
<dt>[1]</dt> 
<dd>the environment variable <b>GRAMMAR_PEG_IMPORT_PLUGINS</b>,</dd> 
<dt>[2]</dt> 
<dd>the environment variable <b>GRAMMAR_PEG_PLUGINS</b>,</dd> 
<dt>[3]</dt> 
<dd>the environment variable <b>GRAMMAR_PLUGINS</b>,</dd> 
<dt>[4]</dt> 
<dd>the path &quot;<i>~/.grammar/peg/import/plugin</i>&quot;</dd> 
<dt>[5]</dt> 
<dd>the path &quot;<i>~/.grammar/peg/plugin</i>&quot;</dd> 
<dt>[6]</dt> 
<dd>the path &quot;<i>~/.grammar/plugin</i>&quot;</dd> 
<dt>[7]</dt> 
<dd>the path &quot;<i>~/.grammar/peg/import/plugins</i>&quot;</dd> 
<dt>[8]</dt> 
<dd>the path &quot;<i>~/.grammar/peg/plugins</i>&quot;</dd> 
<dt>[9]</dt> 
<dd>the path &quot;<i>~/.grammar/plugins</i>&quot;</dd> 
<dt>[10]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\GRAMMAR\PEG\IMPORT\PLUGINS&quot;</dd> 
<dt>[11]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\GRAMMAR\PEG\PLUGINS&quot;</dd> 
<dt>[12]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\GRAMMAR\PLUGINS&quot;</dd>
</dl>
<p>The last three are used only when the package is run on a machine using the Windows(tm) operating system.</p>
<p>The whole system is delivered with three predefined import plugins, namely</p>
<dl> 
<dt>container</dt> 
<dd>See <i>PEG Import Plugin. From CONTAINER format</i> for details.</dd> 
<dt>json</dt> 
<dd>See <i>PEG Import Plugin. From JSON format</i> for details.</dd> 
<dt>peg</dt> 
<dd>See <i>PEG Import Plugin. From PEG format</i> for details.</dd>
</dl>
<p>For readers wishing to write their own import plugin for some format, i.e. <i>plugin writer</i>s, reading and understanding the <i>Parser Tools Impport API</i> specification is an absolute necessity, as it documents the interaction between this package and its plugins in detail.</p> <h2>API</h2> <h3>PACKAGE COMMANDS</h3>
<dl> 
<dt><b>::pt::peg::import</b> <i>objectName</i></dt> 
<dd>This command creates a new import manager object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>Object command</b> and <b>Object methods</b>. The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise.</dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All objects created by the <b>::pt::peg::import</b> command have the following general form:</p>
<dl> 
<dt><b>objectName</b> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>Object methods</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object it is invoked for.</dd> 
<dt><i>objectName</i> <b>import text</b> <i>text</i> ?<i>format</i>?</dt> 
<dd>This method takes the <i>text</i> and converts it from the specified <i>format</i> to the canonical serialization of a parsing expression grammar using the import plugin for the format. An error is thrown if no plugin could be found for the format. The serialization generated by the conversion process is returned as the result of this method. <p>If no format is specified the method defaults to <b>text</b>.</p> <p>The specification of what a <i>canonical</i> serialization is can be found in the section <b>PEG serialization format</b>.</p> <p>The plugin has to conform to the interface documented in the <i>Parser Tools Import API</i> specification.</p> </dd> 
<dt><i>objectName</i> <b>import file</b> <i>path</i> ?<i>format</i>?</dt> 
<dd>This method is a convenient wrapper around the <b>import text</b> method described by the previous item. It reads the contents of the specified file into memory, feeds the result into <b>import text</b> and returns the resulting serialization as its own result.</dd> 
<dt><i>objectName</i> <b>import object text</b> <i>object</i> <i>text</i> ?<i>format</i>?</dt> 
<dd>This method is a convenient wrapper around the <b>import text</b> method described by the previous item. It expects that <i>object</i> is an object command supporting a <b>deserialize</b> method expecting the canonical serialization of a parsing expression grammar. It imports the text using <b>import text</b> and then feeds the resulting serialization into the <i>object</i> via <b>deserialize</b>. This method returns the empty string as it result.</dd> 
<dt><i>objectName</i> <b>import object file</b> <i>object</i> <i>path</i> ?<i>format</i>?</dt> 
<dd>This method behaves like <b>import object text</b>, except that it reads the text to convert from the specified file instead of being given it as argument.</dd> 
<dt><i>objectName</i> <b>includes</b></dt> 
<dd>This method returns a list containing the currently specified paths to use to search for include files when processing input. The order of paths in the list corresponds to the order in which they are used, from first to last, and also corresponds to the order in which they were added to the object.</dd> 
<dt><i>objectName</i> <b>include add</b> <i>path</i></dt> 
<dd>This methods adds the specified <i>path</i> to the list of paths to use to search for include files when processing input. The path is added to the end of the list, causing it to be searched after all previously added paths. The result of the command is the empty string. <p>The method does nothing if the path is already known.</p> </dd> 
<dt><i>objectName</i> <b>include remove</b> <i>path</i></dt> 
<dd>This methods removes the specified <i>path</i> from the list of paths to use to search for include files when processing input. The result of the command is the empty string. <p>The method does nothing if the path is not known.</p> </dd> 
<dt><i>objectName</i> <b>include clear</b></dt> 
<dd>This method clears the list of paths to use to search for include files when processing input. The result of the command is the empty string.</dd>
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
