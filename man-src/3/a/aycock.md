---
title: "aycock(3)"
name: "aycock"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aycock/"
description: "grammar::aycock – Aycock-Horspool-Earley parser generator for Tcl"
---

<p>grammar::aycock – Aycock-Horspool-Earley parser generator for Tcl</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require grammar::aycock ?1.1?</p><p>::aycock::parser grammar ?-verbose?</p><p>parserName parse symList valList ?clientData?</p><p>parserName destroy</p><p>parserName terminals</p><p>parserName nonterminals</p><p>parserName save</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>grammar::aycock</b> package implements a parser generator for the class of parsers described in John Aycock and R. Nigel Horspool. Practical Earley Parsing. <i>The Computer Journal,</i> <i>45</i>(6):620-630, 2002. <i>http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.12.4254</i></p> <h2>PROCEDURES</h2>
<p>The <b>grammar::aycock</b> package exports the single procedure:</p>
<dl> 
<dt><b>::aycock::parser</b> <i>grammar</i> ?<b>-verbose</b>?</dt> 
<dd>Generates a parser for the given <i>grammar</i>, and returns its name. If the optional <b>-verbose</b> flag is given, dumps verbose information relating to the generated parser to the standard output. The returned parser is an object that accepts commands as shown in <b>OBJECT COMMAND</b> below.</dd>
</dl> <h2>OBJECT COMMAND</h2>
<dl> 
<dt><i>parserName</i> <b>parse</b> <i>symList</i> <i>valList</i> ?<i>clientData</i>?</dt> 
<dd>Invokes a parser returned from <b>::aycock::parser</b>. <i>symList</i> is a list of grammar symbols representing the terminals in an input string, and <i>valList</i> is a list of their semantic values. The result is the semantic value of the entire string when parsed.</dd> 
<dt><i>parserName</i> <b>destroy</b></dt> 
<dd>Destroys a parser constructed by <b>::aycock::parser</b>.</dd> 
<dt><i>parserName</i> <b>terminals</b></dt> 
<dd>Returns a list of terminal symbols that may be presented in the <i>symList</i> argument to the <b>parse</b> object command.</dd> 
<dt><i>parserName</i> <b>nonterminals</b></dt> 
<dd>Returns a list of nonterminal symbols that were defined in the parser's grammar.</dd> 
<dt><i>parserName</i> <b>save</b></dt> 
<dd>Returns a Tcl script that will reconstruct the parser without needing all the mechanism of the parser generator at run time. The reconstructed parser depends on a set of commands in the package <b>grammar::aycock::runtime</b>, which is also automatically loaded when the <b>grammar::aycock</b> package is loaded.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>grammar::aycock::parser</b> command accepts a grammar expressed as a Tcl list. The list must be structured as the concatenation of a set of <i>rule</i>s. Each <i>rule</i> comprises a variable number of elements in the list:</p>
<ul> <li>The name of the nonterminal symbol that the rule reduces.</li> <li>The literal string, <b>::=</b></li> <li>Zero or more names of terminal or nonterminal symbols that comprise the right-hand-side of the rule.</li> <li>Finally, a Tcl script to execute when the rule is reduced. Within the given script, a variable called <b>_</b> contains a list of the semantic values of the symbols on the right-hand side. The value returned by the script is expected to be the semantic value of the left-hand side. If the <i>clientData</i> parameter was passed to the <b>parse</b> method, it is available in a variable called <b>clientData</b>. It is permissible for the script to be the empty string. In this case, the semantic value of the rule will be the same as the semantic value of the first symbol on the right-hand side. If the right-hand side is also empty, the semantic value will be the empty string.</li>
</ul>
<p>Parsing is done with an Earley parser, which is not terribly efficient in speed or memory consumption, but which deals effectively with ambiguous grammars. For this reason, the <b>grammar::aycock</b> package is perhaps best adapted to natural-language processing or the parsing of extraordinarily complex languages in which ambiguity can be tolerated.</p> <h2>EXAMPLE</h2>
<p>The following code demonstrates a trivial desk calculator, admitting only <b>+</b>, <b>*</b> and parentheses as its operators. It also shows the format in which the lexical analyzer is expected to present terminal symbols to the parser.</p> <pre>set p [aycock::parser {
    start ::= E {}
    E ::= E + T {expr {[lindex $_ 0] + [lindex $_ 2]}}
    E ::= T {}
    T ::= T * F {expr {[lindex $_ 0] * [lindex $_ 2]}}
    T ::= F {}
    F ::= NUMBER {}
    F ::= ( E ) {lindex $_ 1}
}]
puts [$p parse {(  NUMBER +  NUMBER )  *  ( NUMBER +  NUMBER ) }  {{} 2      {} 3      {} {} {} 7     {} 1      {}}]
$p destroy
</pre><p>The example, when run, prints <b>40</b>.</p><h2>KEYWORDS</h2>
<p>Aycock, Earley, Horspool, parser, compiler</p> <h2>KEYWORDS</h2>
<p>ambiguous, aycock, earley, grammar, horspool, parser, parsing, transducer</p> <h2>CATEGORY</h2>
<p>Grammars and finite automata</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006 by Kevin B. Kenny &lt;kennykb@acm.org&gt;
Redistribution permitted under the terms of the Open Publication License &lt;http://www.opencontent.org/openpub/&gt;
</pre>
