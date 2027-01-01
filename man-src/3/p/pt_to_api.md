---
title: "pt_to_api(3)"
name: "pt_to_api"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_to_api/"
description: "pt_export_api – Parser Tools Export API"
---

<p>pt_export_api – Parser Tools Export API</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>CONVERTER reset</p><p>CONVERTER configure</p><p>CONVERTER configure option</p><p>CONVERTER configure option value...</p><p>CONVERTER convert serial</p><p>::export serial configuration</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This document describes two APIs. First the API shared by all packages for the conversion of Parsing Expression Grammars into some other format, and then the API shared by the packages which implement the export plugins sitting on top of the conversion packages.</p>
<p>Its intended audience are people who wish to create their own converter for some type of output, and/or an export plugin for their or some other converter.</p>
<p>It resides in the Export section of the Core Layer of Parser Tools.</p>
<p>IMAGE: arch_core_export</p> <h2>CONVERTER API</h2>
<p>Any (grammar) export converter has to follow the rules set out below:</p>
<dl> 
<dt>[1]</dt> 
<dd>A converter is a package. Its name is arbitrary, however it is recommended to put it under the <b>::pt::peg::to</b> namespace.</dd> 
<dt>[2]</dt> 
<dd>The package provides either a single Tcl command following the API outlined below, or a class command whose instances follow the same API. The commands which follow the API are called <i>converter commands</i>.</dd> 
<dt>[3]</dt> 
<dd>A converter command has to provide the following three methods with the given signatures and semantics. Converter commands are allowed to provide more methods of their own, but not less, and they may not provide different semantics for the standardized methods.</dd>
</dl> <dl> 
<dt><b>CONVERTER</b> <b>reset</b></dt> 
<dd>This method has to reset the configuration of the converter to its default settings. The result of the method has to be the empty string.</dd> 
<dt><b>CONVERTER</b> <b>configure</b></dt> 
<dd>This method, in this form, has to return a dictionary containing the current configuration of the converter.</dd> 
<dt><b>CONVERTER</b> <b>configure</b> <i>option</i></dt> 
<dd>This method, in this form, has to return the current value of the specified configuration <i>option</i> of the converter. <p>Please read the section <b>Options</b> for the set of standard options any converter has to accept. Any other options accepted by a specific converter will be described in its manpage.</p> </dd> 
<dt><b>CONVERTER</b> <b>configure</b> <i>option</i> <i>value</i>...</dt> 
<dd>This command, in this form, sets the specified <i>option</i>s of the converter to the given <i>value</i>s. <p>Please read the section <b>Options</b> for the set of standard options a converter has to accept. Any other options accepted by a specific converter will be described in its manpage.</p> </dd> 
<dt><b>CONVERTER</b> <b>convert</b> <i>serial</i></dt> 
<dd>This method has to accept the canonical serialization of a parsing expression grammar, as specified in section <b>PEG serialization format</b>, and contained in <i>serial</i>. The result of the method has to be the result of converting the input grammar into whatever the converter is for, per its configuration.</dd>
</dl> <h2>PLUGIN API</h2>
<p>Any (grammar) export plugin has to follow the rules set out below:</p>
<dl> 
<dt>[1]</dt> 
<dd>A plugin is a package.</dd> 
<dt>[2]</dt> 
<dd>The name of a plugin package has the form pt::peg::export::<b>FOO</b>, where <b>FOO</b> is the name of the format the plugin will generate output for.</dd> 
<dt>[3]</dt> 
<dd>The plugin can expect that the package <b>pt::peg::export::plugin</b> is present, as indicator that it was invoked from a genuine plugin manager. <p>It is recommended that a plugin does check for the presence of this package.</p> </dd> 
<dt>[4]</dt> 
<dd>A plugin has to provide a single command, in the global namespace, with the signature shown below. Plugins are allowed to provide more command of their own, but not less, and they may not provide different semantics for the standardized command.</dd>
</dl> <dl> 
<dt><b>::export</b> <i>serial</i> <i>configuration</i></dt> 
<dd>This command has to accept the canonical serialization of a parsing expression grammar and the configuration for the converter invoked by the plugin. The result of the command has to be the result of the converter invoked by the plugin for th input grammar and configuration.</dd>
</dl> <dl> 
<dt>string <i>serial</i></dt> 
<dd>This argument will contain the <i>canonical</i> serialization of the parsing expression grammar for which to generate the output. The specification of what a <i>canonical</i> serialization is can be found in the section <b>PEG serialization format</b>.</dd> 
<dt>dictionary <i>configuration</i></dt> 
<dd>This argument will contain the configuration to configure the converter with before invoking it, as a dictionary mapping from options to values. <p>Please read the section <b>Options</b> for the set of standard options any converter has to accept, and thus any plugin as well. Any other options accepted by a specific plugin will be described in its manpage.</p> </dd>
</dl> <dl> 
<dt>[5]</dt> 
<dd>A single usage cycle of a plugin consists of an invokation of the command <b>export</b>. This call has to leave the plugin in a state where another usage cycle can be run without problems.</dd>
</dl> <h2>OPTIONS</h2>
<p>Each export converter and plugin for an export converter has to accept the options below in their <b>configure</b> method. Converters are allowed to ignore the contents of these options when performing a conversion, but they must not reject them. Plugins are expected to pass the options given to them to the converter they are invoking.</p>
<dl> 
<dt><b>-file</b> string</dt> 
<dd>The value of this option is the name of the file or other entity from which the grammar came, for which the command is run. The default value is <b>unknown</b>.</dd> 
<dt><b>-name</b> string</dt> 
<dd>The value of this option is the name of the grammar we are processing. The default value is <b>a_pe_grammar</b>.</dd> 
<dt><b>-user</b> string</dt> 
<dd>The value of this option is the name of the user for which the command is run. The default value is <b>unknown</b>.</dd>
</dl> <h2>USAGE</h2>
<p>To use a converter do</p> <pre>    # Get the converter (single command here, not class)
    package require the-converter-package
    # Provide a configuration
    theconverter configure ...
    # Perform the conversion
    set result [theconverter convert $thegrammarserial]
    ... process the result ...
</pre><p>To use a plugin <b>FOO</b> do</p><pre>    # Get an export plugin manager
    package require pt::peg::export
    pt::peg::export E
    # Provide a configuration
    E configuration set ...
    # Run the plugin, and the converter inside.
    set result [E export serial $grammarserial FOO]
    ... process the result ...
</pre> <h2>PEG SERIALIZATION FORMAT</h2>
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
