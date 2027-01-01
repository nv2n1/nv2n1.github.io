---
title: "pt_astree(3)"
name: "pt_astree"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_astree/"
description: "pt::ast – Abstract Syntax Tree Serialization"
---

<p>pt::ast – Abstract Syntax Tree Serialization</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pt::ast ?1.2?</p><p>::pt::ast verify serial ?canonvar?</p><p>::pt::ast verify-as-canonical serial</p><p>::pt::ast canonicalize serial</p><p>::pt::ast print serial</p><p>::pt::ast bottomup cmdprefix ast</p><p>cmdprefix ast</p><p>::pt::ast topdown cmdprefix pe</p><p>::pt::ast equal seriala serialb</p><p>::pt::ast new0 s loc ?child...?</p><p>::pt::ast new s start end ?child...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides commands to work with the serializations of abstract syntax trees as managed by the Parser Tools, and specified in section <b>AST serialization format</b>.</p>
<p>This is a supporting package in the Core Layer of Parser Tools.</p>
<p>IMAGE: arch_core_support</p> <h2>API</h2>
<dl> 
<dt><b>::pt::ast</b> <b>verify</b> <i>serial</i> ?<i>canonvar</i>?</dt> 
<dd>This command verifies that the content of <i>serial</i> is a valid serialization of an abstract syntax tree and will throw an error if that is not the case. The result of the command is the empty string. <p>If the argument <i>canonvar</i> is specified it is interpreted as the name of a variable in the calling context. This variable will be written to if and only if <i>serial</i> is a valid regular serialization. Its value will be a boolean, with <b>True</b> indicating that the serialization is not only valid, but also <i>canonical</i>. <b>False</b> will be written for a valid, but non-canonical serialization.</p> <p>For the specification of serializations see the section <b>AST serialization format</b>.</p> </dd> 
<dt><b>::pt::ast</b> <b>verify-as-canonical</b> <i>serial</i></dt> 
<dd>This command verifies that the content of <i>serial</i> is a valid <i>canonical</i> serialization of an abstract syntax tree and will throw an error if that is not the case. The result of the command is the empty string. <p>For the specification of canonical serializations see the section <b>AST serialization format</b>.</p> </dd> 
<dt><b>::pt::ast</b> <b>canonicalize</b> <i>serial</i></dt> 
<dd>This command assumes that the content of <i>serial</i> is a valid <i>regular</i> serialization of an abstract syntax and will throw an error if that is not the case. <p>It will then convert the input into the <i>canonical</i> serialization of the contained tree and return it as its result. If the input is already canonical it will be returned unchanged.</p> <p>For the specification of regular and canonical serializations see the section <b>AST serialization format</b>.</p> </dd> 
<dt><b>::pt::ast</b> <b>print</b> <i>serial</i></dt> 
<dd>This command assumes that the argument <i>serial</i> contains a valid serialization of an abstract syntax tree and returns a string containing that tree in a human readable form. <p>The exact format of this form is not specified and cannot be relied on for parsing or other machine-based activities.</p> <p>For the specification of serializations see the section <b>AST serialization format</b>.</p> </dd> 
<dt><b>::pt::ast</b> <b>bottomup</b> <i>cmdprefix</i> <i>ast</i></dt> 
<dd>This command walks the abstract syntax tree <i>ast</i> from the bottom up to the root, invoking the command prefix <i>cmdprefix</i> for each node. This implies that the children of a node N are handled before N. <p>The command prefix has the signature</p> </dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <i>ast</i></dt> 
<dd>I.e. it is invoked with the ast node the walk is currently at. <p>The result returned by the command prefix replaces <i>ast</i> in the node it was a child of, allowing transformations of the tree.</p> <p>This also means that for all inner node the contents of the children elements are the results of the command prefix invoked for the children of this node.</p> </dd>
</dl> <dl> 
<dt><b>::pt::ast</b> <b>topdown</b> <i>cmdprefix</i> <i>pe</i></dt> 
<dd>This command walks the abstract syntax tree <i>ast</i> from the root down to the leaves, invoking the command prefix <i>cmdprefix</i> for each node. This implies that the children of a node N are handled after N. <p>The command prefix has the same signature as for <b>bottomup</b>, see above.</p> <p>The result returned by the command prefix is <i>ignored</i>.</p> </dd> 
<dt><b>::pt::ast</b> <b>equal</b> <i>seriala</i> <i>serialb</i></dt> 
<dd>This command tests the two sbstract syntax trees <i>seriala</i> and <i>serialb</i> for structural equality. The result of the command is a boolean value. It will be set to <b>true</b> if the trees are identical, and <b>false</b> otherwise. <p>String equality is usable only if we can assume that the two trees are pure Tcl lists.</p> </dd> 
<dt><b>::pt::ast</b> <b>new0</b> <i>s</i> <i>loc</i> ?<i>child</i>...?</dt> 
<dd>This command command constructs the ast for a nonterminal node refering refering to the symbol <i>s</i> at position <i>loc</i> in the input, and the set of child nodes <i>child</i> ..., from left right. The latter may be empty. The constructed node is returned as the result of the command. The end position is <i>loc</i>-1, i.e. one character before the start. This type of node is possible for rules containing optional parts.</dd> 
<dt><b>::pt::ast</b> <b>new</b> <i>s</i> <i>start</i> <i>end</i> ?<i>child</i>...?</dt> 
<dd>This command command constructs the ast for a nonterminal node refering to the symbol <i>s</i> covering the range of positions <i>start</i> to <i>end</i> in the input, and the set of child nodes <i>child</i> ..., from left right. The latter may be empty. The constructed node is returned as the result of the command.</dd>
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
<p>.nf +- Digit 0 0 | 1 | | +- Term 0 2 --- Number 0 2 -+- Digit 1 1 | 2 | | | | +- Digit 2 2 | 0 | | Expression 0 4 --- Factor 0 4 -+----------------------------- AddOp 3 3 | + | | +- Term 4 4 --- Number 4 4 --- Digit 4 4 | 5 .fi</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
