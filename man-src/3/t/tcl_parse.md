---
title: "tcl_parse(3)"
name: "tcl_parse"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_parse/"
description: "doctools::tcl::parse – Processing text in 'subst -novariables' format"
---

<p>doctools::tcl::parse – Processing text in 'subst -novariables' format</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit</p><p>package require fileutil</p><p>package require logger</p><p>package require struct::list</p><p>package require struct::stack</p><p>package require struct::set</p><p>package require treeql</p><p>package require doctools::tcl::parse ?0.2?</p><p>::doctools::tcl::parse text tree text ?root?</p><p>::doctools::tcl::parse file tree path ?root?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands for parsing text with embedded Tcl commands as accepted by the Tcl builtin command <b>subst -novariables</b>. The result of the parsing is an abstract syntax tree.</p>
<p>This is an internal package of doctools, for use by the higher level parsers processing the <i>docidx</i>, <i>doctoc</i>, and <i>doctools</i> markup languages.</p> <h2>API</h2>
<dl> 
<dt><b>::doctools::tcl::parse</b> <b>text</b> <i>tree</i> <i>text</i> ?<i>root</i>?</dt> 
<dd>The command takes the <i>text</i> and parses it under the assumption that it contains a string acceptable to the Tcl builtin command <b>subst -novariables</b>. Errors are thrown otherwise during the parsing. The format used for these errors in described in section <b>Error format</b>. <p>The command returns the empty string as it result. The actual result of the parsing is entered into the tree structure <i>tree</i>, under the node <i>root</i>. If <i>root</i> is not specified the root of <i>tree</i> is used. The <i>tree</i> has to exist and be the command of a tree object which supports the same methods as trees created by the package <b>struct::tree</b>.</p> <p>In case of errors <i>tree</i> will be left in an undefined state.</p> </dd> 
<dt><b>::doctools::tcl::parse</b> <b>file</b> <i>tree</i> <i>path</i> ?<i>root</i>?</dt> 
<dd>The same as <b>text</b>, except that the text to parse is read from the file specified by <i>path</i>.</dd>
</dl> <h2>ERROR FORMAT</h2>
<p>When the parser encounters a problem in the input it will throw an error using the format described here.</p>
<dl> 
<dt>[1]</dt> 
<dd>The message will contain the reason for the problem (unexpected character or end of input in input), the character in question, if any, and the line and column the problem was found at, in a human readable form. This part is not documented further as its format may change as we see fit. It is intended for human consumption, not machine.</dd> 
<dt>[2]</dt> 
<dd>The error code however will contain a machine-readable representation of the problem, in the form of a 5-element list containing, in the order listed below</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>the constant string <b>doctools::tcl::parse</b></dd> 
<dt>[2]</dt> 
<dd>the cause of the problem, one of</dd>
</dl> <dl> 
<dt><b>char</b></dt> 
<dd>Unexpected character in input</dd> 
<dt><b>eof</b></dt> 
<dd>Unexpected end of the input</dd>
</dl> <dl> 
<dt>[3]</dt> 
<dd>The location of the problem as offset from the beginning of the input, counted in characters. Note: Line markers count as one character.</dd> 
<dt>[4]</dt> 
<dd>The line the problem was found on (counted from 1 (one)),</dd> 
<dt>[5]</dt> 
<dd>The column the problem was found at (counted from 0 (zero))</dd>
</dl> <h2>TREE STRUCTURE</h2>
<p>After successfully parsing a string the generated tree will have the following structure:</p>
<dl> 
<dt>[1]</dt> 
<dd>In the following items the word 'root' refers to the node which was specified as the root of the tree when invoking either <b>text</b> or <b>file</b>. This may be the actual root of the tree.</dd> 
<dt>[2]</dt> 
<dd>All the following items further ignore the possibility of pre-existing attributes in the pre-existing nodes. If attributes exists with the same names as the attributes used by the parser the pre-existing values are written over. Attributes with names not clashing with the parser's attributes are not touched.</dd> 
<dt>[3]</dt> 
<dd>The root node has no attributes.</dd> 
<dt>[4]</dt> 
<dd>All other nodes have the attributes</dd>
</dl> <dl> 
<dt>type</dt> 
<dd>The value is a string from the set { Command , Text , Word }</dd> 
<dt>range</dt> 
<dd>The value is either empty or a 2-element list containing integer numbers. The numbers are the offsets of the first and last character in the input text, of the token described by the node,.</dd> 
<dt>line</dt> 
<dd>The value is an integer, it describes the line in the input the token described by the node ends on. Lines are counted from 1 (<b>one</b>).</dd> 
<dt>col</dt> 
<dd>The value is an integer, it describes the column in the line in the input the token described by the node ends on. Columns are counted from 0 (<b>zero</b>).</dd>
</dl> <dl> 
<dt>[5]</dt> 
<dd>The children of the root, if any, are of type Command and Text, in semi-alternation. This means: After a Text node a Command node has to follow, and anything can follow a Command node, a Text or other Command node.</dd> 
<dt>[6]</dt> 
<dd>The children of a Command node, if any, are of type Command, and Text, and Word, they describe the arguments of the command.</dd> 
<dt>[7]</dt> 
<dd>The children of a Word node, if any, are of type Command, Text, in semi-alternation. This means: After a Text node a Command node has to follow, and anything can follow a Command node, a Text or other Command node.</dd> 
<dt>[8]</dt> 
<dd>A Word node without children represents the empty string.</dd> 
<dt>[9]</dt> 
<dd>All Text nodes are leaves of the tree.</dd> 
<dt>[10]</dt> 
<dd>All leaves of the tree are either Text or Command nodes. Word nodes cannot be leaves.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>Tcl syntax, command, doctools, parser, subst, word</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
