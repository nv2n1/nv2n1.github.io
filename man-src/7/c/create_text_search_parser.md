---
title: "create_text_search_parser(7)"
name: "create_text_search_parser"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_text_search_parser/"
description: "create_text_search_parser – define a new text search parser"
---

<p>CREATE_TEXT_SEARCH_PARSER – define a new text search parser</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE TEXT SEARCH PARSER name (
    START = start_function ,
    GETTOKEN = gettoken_function ,
    END = end_function ,
    LEXTYPES = lextypes_function
    [, HEADLINE = headline_function ]
)</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE TEXT SEARCH PARSER</b> creates a new text search parser. A text search parser defines a method for splitting a text string into tokens and assigning types (categories) to the tokens. A parser is not particularly useful by itself, but must be bound into a text search configuration along with some text search dictionaries to be used for searching.</p>
<p>If a schema name is given then the text search parser is created in the specified schema. Otherwise it is created in the current schema.</p>
<p>You must be a superuser to use <b>CREATE TEXT SEARCH PARSER</b>. (This restriction is made because an erroneous text search parser definition could confuse or even crash the server.)</p>
<p>Refer to Chapter 12 for further information.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of the text search parser to be created. The name can be schema-qualified.</p>
<p><i>start_function</i></p>
<p>The name of the start function for the parser.</p>
<p><i>gettoken_function</i></p>
<p>The name of the get-next-token function for the parser.</p>
<p><i>end_function</i></p>
<p>The name of the end function for the parser.</p>
<p><i>lextypes_function</i></p>
<p>The name of the lextypes function for the parser (a function that returns information about the set of token types it produces).</p>
<p><i>headline_function</i></p>
<p>The name of the headline function for the parser (a function that summarizes a set of tokens).</p>
<p>The function names can be schema-qualified if necessary. Argument types are not given, since the argument list for each type of function is predetermined. All except the headline function are required.</p>
<p>The arguments can appear in any order, not only the one shown above.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>CREATE TEXT SEARCH PARSER</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER TEXT SEARCH PARSER (<b><a href="/docs/linux/man/7-alter_text_search_parser/">ALTER_TEXT_SEARCH_PARSER</a></b>(7)), DROP TEXT SEARCH PARSER (<b><a href="/docs/linux/man/7-drop_text_search_parser/">DROP_TEXT_SEARCH_PARSER</a></b>(7))</p>
