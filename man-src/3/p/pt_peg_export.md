---
title: "pt_peg_export(3)"
name: "pt_peg_export"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_peg_export/"
description: "pt::peg::export – PEG Export"
---

<p>pt::peg::export – PEG Export</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit</p><p>package require struct::map</p><p>package require pt::peg</p><p>package require pluginmgr</p><p>package require pt::peg::export ?1.0.2?</p><p>::pt::peg::export objectName</p><p>objectName method ?arg arg ...?</p><p>objectName destroy</p><p>objectName export serial serial ?format?</p><p>objectName export object object ?format?</p><p>objectName configuration names</p><p>objectName configuration get</p><p>objectName configuration set name ?value?</p><p>objectName configuration unset pattern...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides a manager for parsing expression grammars, with each instance handling a set of plugins for the export of them to other formats, i.e. their conversion to, for example <i>nroff</i>, <i>HTML</i>, etc.</p>
<p>It resides in the Export section of the Core Layer of Parser Tools, and is one of the three pillars the management of parsing expression grammars resides on.</p>
<p>IMAGE: arch_core_export</p>
<p>The other two pillars are, as shown above</p>
<dl> 
<dt>[1]</dt> 
<dd><i>PEG Import</i>, and</dd> 
<dt>[2]</dt> 
<dd><i>PEG Storage</i></dd>
</dl>
<p>For information about the data structure which is the major input to the manager objects provided by this package see the section <b>PEG serialization format</b>.</p>
<p>The plugin system of this class is based on the package <b>pluginmgr</b>, and configured to look for plugins using</p>
<dl> 
<dt>[1]</dt> 
<dd>the environment variable <b>GRAMMAR_PEG_EXPORT_PLUGINS</b>,</dd> 
<dt>[2]</dt> 
<dd>the environment variable <b>GRAMMAR_PEG_PLUGINS</b>,</dd> 
<dt>[3]</dt> 
<dd>the environment variable <b>GRAMMAR_PLUGINS</b>,</dd> 
<dt>[4]</dt> 
<dd>the path &quot;<i>~/.grammar/peg/export/plugin</i>&quot;</dd> 
<dt>[5]</dt> 
<dd>the path &quot;<i>~/.grammar/peg/plugin</i>&quot;</dd> 
<dt>[6]</dt> 
<dd>the path &quot;<i>~/.grammar/plugin</i>&quot;</dd> 
<dt>[7]</dt> 
<dd>the path &quot;<i>~/.grammar/peg/export/plugins</i>&quot;</dd> 
<dt>[8]</dt> 
<dd>the path &quot;<i>~/.grammar/peg/plugins</i>&quot;</dd> 
<dt>[9]</dt> 
<dd>the path &quot;<i>~/.grammar/plugins</i>&quot;</dd> 
<dt>[10]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\GRAMMAR\PEG\EXPORT\PLUGINS&quot;</dd> 
<dt>[11]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\GRAMMAR\PEG\PLUGINS&quot;</dd> 
<dt>[12]</dt> 
<dd>the registry entry &quot;HKEY_CURRENT_USER\SOFTWARE\GRAMMAR\PLUGINS&quot;</dd>
</dl>
<p>The last three are used only when the package is run on a machine using the Windows(tm) operating system.</p>
<p>The whole system is delivered with three predefined export plugins, namely</p>
<dl> 
<dt>container</dt> 
<dd>See <i>PEG Export Plugin. To CONTAINER format</i> for details.</dd> 
<dt>json</dt> 
<dd>See <i>PEG Export Plugin. To JSON format</i> for details.</dd> 
<dt>peg</dt> 
<dd>See <i>PEG Export Plugin. To PEG format</i> for details.</dd>
</dl>
<p>For readers wishing to write their own export plugin for some format, i.e. <i>plugin writer</i>s, reading and understanding the <i>Parser Tools Export API</i> specification is an absolute necessity, as it documents the interaction between this package and its plugins in detail.</p> <h2>API</h2> <h3>PACKAGE COMMANDS</h3>
<dl> 
<dt><b>::pt::peg::export</b> <i>objectName</i></dt> 
<dd>This command creates a new export manager object with an associated Tcl command whose name is <i>objectName</i>. This <i>object</i> command is explained in full detail in the sections <b>Object command</b> and <b>Object methods</b>. The object command will be created under the current namespace if the <i>objectName</i> is not fully qualified, and in the specified namespace otherwise.</dd>
</dl> <h3>OBJECT COMMAND</h3>
<p>All objects created by the <b>::pt::peg::export</b> command have the following general form:</p>
<dl> 
<dt><b>objectName</b> <b>method</b> ?<i>arg arg ...</i>?</dt> 
<dd>The method <b>method</b> and its <i>arg</i>'uments determine the exact behavior of the command. See section <b>Object methods</b> for the detailed specifications.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the object it is invoked for.</dd> 
<dt><i>objectName</i> <b>export serial</b> <i>serial</i> ?<i>format</i>?</dt> 
<dd>This method takes the canonical serialization of a parsing expression grammar stored in <i>serial</i> and converts it to the specified <i>format</i>, using the export plugin for the format. This will fail with an error if no plugin could be found for the format. The string generated by the conversion process is returned as the result of this method. <p>If no format is specified the method defaults to <b>text</b>.</p> <p>The specification of what a <i>canonical</i> serialization is can be found in the section <b>PEG serialization format</b>.</p> <p>The plugin has to conform to the interface documented in the <i>Parser Tools Export API</i> specification.</p> </dd> 
<dt><i>objectName</i> <b>export object</b> <i>object</i> ?<i>format</i>?</dt> 
<dd>This method is a convenient wrapper around the <b>export serial</b> method described by the previous item. It expects that <i>object</i> is an object command supporting a <b>serialize</b> method returning the canonical serialization of a parsing expression grammar. It invokes that method, feeds the result into <b>export serial</b> and returns the resulting string as its own result.</dd> 
<dt><i>objectName</i> <b>configuration names</b></dt> 
<dd>This method returns a list containing the names of all configuration options currently known to the object.</dd> 
<dt><i>objectName</i> <b>configuration get</b></dt> 
<dd>This method returns a dictionary containing the names and values of all configuration options currently known to the object.</dd> 
<dt><i>objectName</i> <b>configuration set</b> <i>name</i> ?<i>value</i>?</dt> 
<dd>This method sets the configuration option <i>name</i> to the specified <i>value</i> and returns the new value of the option. <p>If no value is specified it simply returns the current value, without changing it.</p> <p>Note that these configuration options and their values are simply passed to a plugin when the actual export is performed. It is the plugin which checks the validity, not the manager.</p> </dd> 
<dt><i>objectName</i> <b>configuration unset</b> <i>pattern</i>...</dt> 
<dd>This method unsets all configuration options matching the specified glob <i>pattern</i>s. If no pattern is specified it will unset all currently defined configuration options.</dd>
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
