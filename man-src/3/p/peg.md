---
title: "peg(3)"
name: "peg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-peg/"
description: "grammar::peg – Create and manipulate parsing expression grammars"
---

<p>grammar::peg – Create and manipulate parsing expression grammars</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit</p><p>package require grammar::peg ?0.3?</p><p>::grammar::peg pegName ?=|:=|&lt;--|as|deserialize src?</p><p>pegName destroy</p><p>pegName clear</p><p>pegName = srcPEG</p><p>pegName --&gt; dstPEG</p><p>pegName serialize</p><p>pegName deserialize serialization</p><p>pegName is valid</p><p>pegName start ?pe?</p><p>pegName nonterminals</p><p>pegName nonterminal add nt pe</p><p>pegName nonterminal delete nt1 ?nt2 ...?</p><p>pegName nonterminal exists nt</p><p>pegName nonterminal rename nt ntnew</p><p>pegName nonterminal mode nt ?mode?</p><p>pegName nonterminal rule nt</p><p>pegName unknown nonterminals</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a container class for <i>parsing expression grammars</i> (Short: PEG). It allows the incremental definition of the grammar, its manipulation and querying of the definition. The package neither provides complex operations on the grammar, nor has it the ability to execute a grammar definition for a stream of symbols. Two packages related to this one are <b>grammar::mengine</b> and <b>grammar::peg::interpreter</b>. The first of them defines a general virtual machine for the matching of a character stream, and the second implements an interpreter for parsing expression grammars on top of that virtual machine.</p> <h3>TERMS &amp; CONCEPTS</h3>
<p>PEGs are similar to context-free grammars, but not equivalent; in some cases PEGs are strictly more powerful than context-free grammars (there exist PEGs for some non-context-free languages). The formal mathematical definition of parsing expressions and parsing expression grammars can be found in section <b>PARSING EXPRESSION GRAMMARS</b>.</p>
<p>In short, we have <i>terminal symbols</i>, which are the most basic building blocks for <i>sentences</i>, and <i>nonterminal symbols</i> with associated <i>parsing expressions</i>, defining the grammatical structure of the sentences. The two sets of symbols are distinctive, and do not overlap. When speaking about symbols the word &quot;symbol&quot; is often left out. The union of the sets of terminal and nonterminal symbols is called the set of <i>symbols</i>.</p>
<p>Here the set of <i>terminal symbols</i> is not explicitly managed, but implicitly defined as the set of all characters. Note that this means that we inherit from Tcl the ability to handle all of Unicode.</p>
<p>A pair of <i>nonterminal</i> and <i>parsing expression</i> is also called a <i>grammatical rule</i>, or <i>rule</i> for short. In the context of a rule the nonterminal is often called the left-hand-side (LHS), and the parsing expression the right-hand-side (RHS).</p>
<p>The <i>start expression</i> of a grammar is a parsing expression from which all the sentences contained in the language specified by the grammar are <i>derived</i>. To make the understanding of this term easier let us assume for a moment that the RHS of each rule, and the start expression, is either a sequence of symbols, or a series of alternate parsing expressions. In the latter case the rule can be seen as a set of rules, each providing one alternative for the nonterminal. A parsing expression A' is now a derivation of a parsing expression A if we pick one of the nonterminals N in the expression, and one of the alternative rules R for N, and then replace the nonterminal in A with the RHS of the chosen rule. Here we can see why the terminal symbols are called such. They cannot be expanded any further, thus terminate the process of deriving new expressions. An example</p>
 <pre>    Rules
      (1)  A &lt;- a B c
      (2a) B &lt;- d B
      (2b) B &lt;- e
    Some derivations, using starting expression A.
      A -/1/-&gt; a B c -/2a/-&gt; a d B c -/2b/-&gt; a d e c
</pre> <p>A derived expression containing only terminal symbols is a <i>sentence</i>. The set of all sentences which can be derived from the start expression is the <i>language</i> of the grammar.</p>
<p>Some definitions for nonterminals and expressions:</p>
<dl> 
<dt>[1]</dt> 
<dd>A nonterminal A is called <i>reachable</i> if it is possible to derive a parsing expression from the start expression which contains A.</dd> 
<dt>[2]</dt> 
<dd>A nonterminal A is called <i>useful</i> if it is possible to derive a sentence from it.</dd> 
<dt>[3]</dt> 
<dd>A nonterminal A is called <i>recursive</i> if it is possible to derive a parsing expression from it which contains A, again.</dd> 
<dt>[4]</dt> 
<dd>The <i>FIRST set</i> of a nonterminal A contains all the symbols which can occur of as the leftmost symbol in a parsing expression derived from A. If the FIRST set contains A itself then that nonterminal is called <i>left-recursive</i>.</dd> 
<dt>[5]</dt> 
<dd>The <i>LAST set</i> of a nonterminal A contains all the symbols which can occur of as the rightmost symbol in a parsing expression derived from A. If the LAST set contains A itself then that nonterminal is called <i>right-recursive</i>.</dd> 
<dt>[6]</dt> 
<dd>The <i>FOLLOW set</i> of a nonterminal A contains all the symbols which can occur after A in a parsing expression derived from the start expression.</dd> 
<dt>[7]</dt> 
<dd>A nonterminal (or parsing expression) is called <i>nullable</i> if the empty sentence can be derived from it.</dd>
</dl>
<p>And based on the above definitions for grammars:</p>
<dl> 
<dt>[1]</dt> 
<dd>A grammar G is <i>recursive</i> if and only if it contains a nonterminal A which is recursive. The terms <i>left-</i> and <i>right-recursive</i>, and <i>useful</i> are analogously defined.</dd> 
<dt>[2]</dt> 
<dd>A grammar is <i>minimal</i> if it contains only <i>reachable</i> and <i>useful</i> nonterminals.</dd> 
<dt>[3]</dt> 
<dd>A grammar is <i>wellformed</i> if it is not left-recursive. Such grammars are also <i>complete</i>, which means that they always succeed or fail on all input sentences. For an incomplete grammar on the other hand input sentences exist for which an attempt to match them against the grammar will not terminate.</dd> 
<dt>[4]</dt> 
<dd>As we wish to allow ourselves to build a grammar incrementally in a container object we will encounter stages where the RHS of one or more rules reference symbols which are not yet known to the container. Such a grammar we call <i>invalid</i>. We cannot use the term <i>incomplete</i> as this term is already taken, see the last item.</dd>
</dl> <h3>CONTAINER CLASS API</h3>
<p>The package exports the API described here.</p>
<dl> 
<dt><b>::grammar::peg</b> <i>pegName</i> ?<b>=</b>|<b>:=</b>|<b>&lt;--</b>|<b>as</b>|<b>deserialize</b> <i>src</i>?</dt> 
<dd>The command creates a new container object for a parsing expression grammar and returns the fully qualified name of the object command as its result. The API the returned command is following is described in the section <b>CONTAINER OBJECT API</b>. It may be used to invoke various operations on the container and the grammar within. <p>The new container, i.e. grammar will be empty if no <i>src</i> is specified. Otherwise it will contain a copy of the grammar contained in the <i>src</i>. The <i>src</i> has to be a container object reference for all operators except <b>deserialize</b>. The <b>deserialize</b> operator requires <i>src</i> to be the serialization of a parsing expression grammar instead.</p> <p>An empty grammar has no nonterminal symbols, and the start expression is the empty expression, i.e. epsilon. It is <i>valid</i>, but not <i>useful</i>.</p> </dd>
</dl> <h3>CONTAINER OBJECT API</h3>
<p>All grammar container objects provide the following methods for the manipulation of their contents:</p>
<dl> 
<dt><i>pegName</i> <b>destroy</b></dt> 
<dd>Destroys the grammar, including its storage space and associated command.</dd> 
<dt><i>pegName</i> <b>clear</b></dt> 
<dd>Clears out the definition of the grammar contained in <i>pegName</i>, but does <i>not</i> destroy the object.</dd> 
<dt><i>pegName</i> <b>=</b> <i>srcPEG</i></dt> 
<dd>Assigns the contents of the grammar contained in <i>srcPEG</i> to <i>pegName</i>, overwriting any existing definition. This is the assignment operator for grammars. It copies the grammar contained in the grammar object <i>srcPEG</i> over the grammar definition in <i>pegName</i>. The old contents of <i>pegName</i> are deleted by this operation. <p>This operation is in effect equivalent to</p>  </dd>
</dl> <pre>    <i>pegName</i> <b>deserialize</b> [<i>srcPEG</i> <b>serialize</b>]
</pre> <dl> 
<dt><i>pegName</i> <b>--&gt;</b> <i>dstPEG</i></dt> 
<dd>This is the reverse assignment operator for grammars. It copies the automation contained in the object <i>pegName</i> over the grammar definition in the object <i>dstPEG</i>. The old contents of <i>dstPEG</i> are deleted by this operation. <p>This operation is in effect equivalent to</p>  </dd>
</dl> <pre>    <i>dstPEG</i> <b>deserialize</b> [<i>pegName</i> <b>serialize</b>]
</pre> <dl> 
<dt><i>pegName</i> <b>serialize</b></dt> 
<dd>This method serializes the grammar stored in <i>pegName</i>. In other words it returns a tcl <i>value</i> completely describing that grammar. This allows, for example, the transfer of grammars over arbitrary channels, persistence, etc. This method is also the basis for both the copy constructor and the assignment operator. <p>The result of this method has to be semantically identical over all implementations of the <b>grammar::peg</b> interface. This is what will enable us to copy grammars between different implementations of the same interface.</p> <p>The result is a list of four elements with the following structure:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The constant string <b>grammar::peg</b>.</dd> 
<dt>[2]</dt> 
<dd>A dictionary. Its keys are the names of all known nonterminal symbols, and their associated values are the parsing expressions describing their sentennial structure.</dd> 
<dt>[3]</dt> 
<dd>A dictionary. Its keys are the names of all known nonterminal symbols, and their associated values hints to a matcher regarding the semantic values produced by the symbol.</dd> 
<dt>[4]</dt> 
<dd>The last item is a parsing expression, the <i>start expression</i> of the grammar.</dd>
</dl> <p>Assuming the following PEG for simple mathematical expressions</p>
 <pre>    Digit      &lt;- '0'/'1'/'2'/'3'/'4'/'5'/'6'/'7'/'8'/'9'
    Sign       &lt;- '+' / '-'
    Number     &lt;- Sign? Digit+
    Expression &lt;- '(' Expression ')' / (Factor (MulOp Factor)*)
    MulOp      &lt;- '*' / '/'
    Factor     &lt;- Term (AddOp Term)*
    AddOp      &lt;- '+'/'-'
    Term       &lt;- Number
</pre> <p>a possible serialization is</p>
 <pre>    grammar::peg \
    {Expression {/ {x ( Expression )} {x Factor {* {x MulOp Factor}}}} \
     Factor     {x Term {* {x AddOp Term}}} \
     Term       Number \
     MulOp      {/ * /} \
     AddOp      {/ + -} \
     Number     {x {? Sign} {+ Digit}} \
     Sign       {/ + -} \
     Digit      {/ 0 1 2 3 4 5 6 7 8 9} \
    } \
    {Expression value     Factor     value \
     Term       value     MulOp      value \
     AddOp      value     Number     value \
     Sign       value     Digit      value \
    }
    Expression
</pre> <p>A possible one, because the order of the nonterminals in the dictionary is not relevant.</p>
<dl> 
<dt><i>pegName</i> <b>deserialize</b> <i>serialization</i></dt> 
<dd>This is the complement to <b>serialize</b>. It replaces the grammar definition in <i>pegName</i> with the grammar described by the <i>serialization</i> value. The old contents of <i>pegName</i> are deleted by this operation.</dd> 
<dt><i>pegName</i> <b>is valid</b></dt> 
<dd>A predicate. It tests whether the PEG in <i>pegName</i> is <i>valid</i>. See section <b>TERMS &amp; CONCEPTS</b> for the definition of this grammar property. The result is a boolean value. It will be set to <b>true</b> if the PEG has the tested property, and <b>false</b> otherwise.</dd> 
<dt><i>pegName</i> <b>start</b> ?<i>pe</i>?</dt> 
<dd>This method defines the <i>start expression</i> of the grammar. It replaces the previously defined start expression with the parsing expression <i>pe</i>. The method fails and throws an error if <i>pe</i> does not contain a valid parsing expression as specified in the section <b>PARSING EXPRESSIONS</b>. In that case the existing start expression is not changed. The method returns the empty string as its result. <p>If the method is called without an argument it will return the currently defined start expression.</p> </dd> 
<dt><i>pegName</i> <b>nonterminals</b></dt> 
<dd>Returns the set of all nonterminal symbols known to the grammar.</dd> 
<dt><i>pegName</i> <b>nonterminal add</b> <i>nt</i> <i>pe</i></dt> 
<dd>This method adds the nonterminal <i>nt</i> and its associated parsing expression <i>pe</i> to the set of nonterminal symbols and rules of the PEG contained in the object <i>pegName</i>. The method fails and throws an error if either the string <i>nt</i> is already known as a symbol of the grammar, or if <i>pe</i> does not contain a valid parsing expression as specified in the section <b>PARSING EXPRESSIONS</b>. In that case the current set of nonterminal symbols and rules is not changed. The method returns the empty string as its result.</dd> 
<dt><i>pegName</i> <b>nonterminal delete</b> <i>nt1</i> ?<i>nt2</i> ...?</dt> 
<dd>This method removes the named symbols <i>nt1</i>, <i>nt2</i> from the set of nonterminal symbols of the PEG contained in the object <i>pegName</i>. The method fails and throws an error if any of the strings is not known as a nonterminal symbol. In that case the current set of nonterminal symbols is not changed. The method returns the empty string as its result. <p>The stored grammar becomes invalid if the deleted nonterminals are referenced by the RHS of still-known rules.</p> </dd> 
<dt><i>pegName</i> <b>nonterminal exists</b> <i>nt</i></dt> 
<dd>A predicate. It tests whether the nonterminal symbol <i>nt</i> is known to the PEG in <i>pegName</i>. The result is a boolean value. It will be set to <b>true</b> if the symbol <i>nt</i> is known, and <b>false</b> otherwise.</dd> 
<dt><i>pegName</i> <b>nonterminal rename</b> <i>nt</i> <i>ntnew</i></dt> 
<dd>This method renames the nonterminal symbol <i>nt</i> to <i>ntnew</i>. The method fails and throws an error if either <i>nt</i> is not known as a nonterminal, or if <i>ntnew</i> is a known symbol. The method returns the empty string as its result.</dd> 
<dt><i>pegName</i> <b>nonterminal mode</b> <i>nt</i> ?<i>mode</i>?</dt> 
<dd>This mode returns or sets the semantic mode associated with the nonterminal symbol <i>nt</i>. If no <i>mode</i> is specified the current mode of the nonterminal is returned. Otherwise the current mode is set to <i>mode</i>. The method fails and throws an error if <i>nt</i> is not known as a nonterminal. The grammar interpreter implemented by the package <b>grammar::peg::interpreter</b> recognizes the following modes:</dd>
</dl> <dl> 
<dt>value</dt> 
<dd>The semantic value of the nonterminal is the abstract syntax tree created from the AST's of the RHS and a node for the nonterminal itself.</dd> 
<dt>match</dt> 
<dd>The semantic value of the nonterminal is an the abstract syntax tree consisting of single a node for the string matched by the RHS. The ASTs generated by the RHS are discarded.</dd> 
<dt>leaf</dt> 
<dd>The semantic value of the nonterminal is an the abstract syntax tree consisting of single a node for the nonterminal itself. The ASTs generated by the RHS are discarded.</dd> 
<dt>discard</dt> 
<dd>The nonterminal has no semantic value. The ASTs generated by the RHS are discarded (as well).</dd>
</dl> <dl> 
<dt><i>pegName</i> <b>nonterminal rule</b> <i>nt</i></dt> 
<dd>This method returns the parsing expression associated with the nonterminal <i>nt</i>. The method fails and throws an error if <i>nt</i> is not known as a nonterminal.</dd> 
<dt><i>pegName</i> <b>unknown nonterminals</b></dt> 
<dd>This method returns a list containing the names of all nonterminal symbols which are referenced on the RHS of a grammatical rule, but have no rule definining their structure. In other words, a list of the nonterminal symbols which make the grammar invalid. The grammar is valid if this list is empty.</dd>
</dl> <h3>PARSING EXPRESSIONS</h3>
<p>Various methods of PEG container objects expect a parsing expression as their argument, or will return such. This section specifies the format such parsing expressions are in.</p>
<dl> 
<dt>[1]</dt> 
<dd>The string <b>epsilon</b> is an atomic parsing expression. It matches the empty string.</dd> 
<dt>[2]</dt> 
<dd>The string <b>alnum</b> is an atomic parsing expression. It matches any alphanumeric character.</dd> 
<dt>[3]</dt> 
<dd>The string <b>alpha</b> is an atomic parsing expression. It matches any alphabetical character.</dd> 
<dt>[4]</dt> 
<dd>The string <b>dot</b> is an atomic parsing expression. It matches any character.</dd> 
<dt>[5]</dt> 
<dd>The expression [list t <b>x</b>] is an atomic parsing expression. It matches the terminal string <b>x</b>.</dd> 
<dt>[6]</dt> 
<dd>The expression [list n <b>A</b>] is an atomic parsing expression. It matches the nonterminal <b>A</b>.</dd> 
<dt>[7]</dt> 
<dd>For parsing expressions <b>e1</b>, <b>e2</b>, ... the result of [list / <b>e1</b> <b>e2</b> ... ] is a parsing expression as well. This is the <i>ordered choice</i>, aka <i>prioritized choice</i>.</dd> 
<dt>[8]</dt> 
<dd>For parsing expressions <b>e1</b>, <b>e2</b>, ... the result of [list x <b>e1</b> <b>e2</b> ... ] is a parsing expression as well. This is the <i>sequence</i>.</dd> 
<dt>[9]</dt> 
<dd>For a parsing expression <b>e</b> the result of [list * <b>e</b>] is a parsing expression as well. This is the <i>kleene closure</i>, describing zero or more repetitions.</dd> 
<dt>[10]</dt> 
<dd>For a parsing expression <b>e</b> the result of [list + <b>e</b>] is a parsing expression as well. This is the <i>positive kleene closure</i>, describing one or more repetitions.</dd> 
<dt>[11]</dt> 
<dd>For a parsing expression <b>e</b> the result of [list &amp; <b>e</b>] is a parsing expression as well. This is the <i>and lookahead predicate</i>.</dd> 
<dt>[12]</dt> 
<dd>For a parsing expression <b>e</b> the result of [list ! <b>e</b>] is a parsing expression as well. This is the <i>not lookahead predicate</i>.</dd> 
<dt>[13]</dt> 
<dd>For a parsing expression <b>e</b> the result of [list ? <b>e</b>] is a parsing expression as well. This is the <i>optional input</i>.</dd>
</dl>
<p>Examples of parsing expressions where already shown, in the description of the method <b>serialize</b>.</p> <h2>PARSING EXPRESSION GRAMMARS</h2>
<p>For the mathematically inclined, a PEG is a 4-tuple (VN,VT,R,eS) where</p>
<ul> <li>VN is a set of <i>nonterminal symbols</i>,</li> <li>VT is a set of <i>terminal symbols</i>,</li> <li>R is a finite set of rules, where each rule is a pair (A,e), A in VN, and <i>e</i> a <i>parsing expression</i>.</li> <li>eS is a parsing expression, the <i>start expression</i>.</li>
</ul>
<p>Further constraints are</p>
<ul> <li>The intersection of VN and VT is empty.</li> <li>For all A in VT exists exactly one pair (A,e) in R. In other words, R is a function from nonterminal symbols to parsing expressions.</li>
</ul>
<p>Parsing expression are inductively defined via</p>
<ul> <li>The empty string (epsilon) is a parsing expression.</li> <li>A terminal symbol <i>a</i> is a parsing expression.</li> <li>A nonterminal symbol <i>A</i> is a parsing expression.</li> <li><i>e1</i><i>e2</i> is a parsing expression for parsing expressions <i>e1</i> and <i>2</i>. This is called <i>sequence</i>.</li> <li><i>e1</i>/<i>e2</i> is a parsing expression for parsing expressions <i>e1</i> and <i>2</i>. This is called <i>ordered choice</i>.</li> <li><i>e</i>* is a parsing expression for parsing expression <i>e</i>. This is called <i>zero-or-more repetitions</i>, also known as <i>kleene closure</i>.</li> <li><i>e</i>+ is a parsing expression for parsing expression <i>e</i>. This is called <i>one-or-more repetitions</i>, also known as <i>positive kleene closure</i>.</li> <li>!<i>e</i> is a parsing expression for parsing expression <i>e1</i>. This is called a <i>not lookahead predicate</i>.</li> <li>&amp;<i>e</i> is a parsing expression for parsing expression <i>e1</i>. This is called an <i>and lookahead predicate</i>.</li>
</ul>
<p>PEGs are used to define a grammatical structure for streams of symbols over VT. They are a modern phrasing of older formalisms invented by Alexander Birham. These formalisms were called TS (TMG recognition scheme), and gTS (generalized TS). Later they were renamed to TPDL (Top-Down Parsing Languages) and gTPDL (generalized TPDL).</p>
<p>They can be easily implemented by recursive descent parsers with backtracking. This makes them relatives of LL(k) Context-Free Grammars.</p> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>The Packrat Parsing and Parsing Expression Grammars Page</i> [http://www.pdos.lcs.mit.edu/~baford/packrat/], by Bryan Ford, Massachusetts Institute of Technology. This is the main entry page to PEGs, and their realization through Packrat Parsers.</dd> 
<dt>[2]</dt> 
<dd><i>Parsing Techniques - A Practical Guide </i> [http://www.cs.vu.nl/~dick/PTAPG.html], an online book offering a clear, accessible, and thorough discussion of many different parsing techniques with their interrelations and applicabilities, including error recovery techniques.</dd> 
<dt>[3]</dt> 
<dd><i>Compilers and Compiler Generators</i> [http://scifac.ru.ac.za/compilers/], an online book using CoCo/R, a generator for recursive descent parsers.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>grammar_peg</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>LL(k), TDPL, context-free languages, expression, grammar, parsing, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Grammars and finite automata</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
