---
title: "xmparsetable(3)"
name: "xmparsetable"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmparsetable/"
description: "XmParseTable – Data type for a compound string parse table \"XmParseTable\" \"data types\" \"XmParseTable\""
---

<p><b>XmParseTable</b> – Data type for a compound string parse table &quot;XmParseTable&quot; &quot;data types&quot; &quot;XmParseTable&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>XmParseTable</b> is the data type for an array of parse mappings (objects of type <b>XmParseMapping</b>).</p>
<p>A parse table is used by some routines that parse and unparse compound strings. The table is an ordered list of parse mappings. A parsing routine that uses a parse table scans the input text and searches the parse mappings, in order, for one containing a pattern that matches the input text. The matching parse mapping supplies a compound string to be included in the compound string under construction.</p>
<p>An unparsing routine that uses a parse table searches the parse mappings, in order, for one containing a compound string that matches the input compound string. The unparsing routine can then include the parse mapping's text pattern in the output text under construction.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmparsemapping/">XmParseMapping</a></b>(3), <b><a href="/docs/linux/man/3-xmparsetablefree/">XmParseTableFree</a></b>(3), and <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3).</p>
