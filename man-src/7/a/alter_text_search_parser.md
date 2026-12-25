---
title: "alter_text_search_parser(7)"
name: "alter_text_search_parser"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_text_search_parser/"
description: "alter_text_search_parser – change the definition of a text search parser"
---

<p>ALTER_TEXT_SEARCH_PARSER – change the definition of a text search parser</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER TEXT SEARCH PARSER name RENAME TO new_name
ALTER TEXT SEARCH PARSER name SET SCHEMA new_schema</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER TEXT SEARCH PARSER</b> changes the definition of a text search parser. Currently, the only supported functionality is to change the parser's name.</p>
<p>You must be a superuser to use <b>ALTER TEXT SEARCH PARSER</b>.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing text search parser.</p>
<p><i>new_name</i></p>
<p>The new name of the text search parser.</p>
<p><i>new_schema</i></p>
<p>The new schema for the text search parser.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER TEXT SEARCH PARSER</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE TEXT SEARCH PARSER (<b><a href="/docs/linux/man/7-create_text_search_parser/">CREATE_TEXT_SEARCH_PARSER</a></b>(7)), DROP TEXT SEARCH PARSER (<b><a href="/docs/linux/man/7-drop_text_search_parser/">DROP_TEXT_SEARCH_PARSER</a></b>(7))</p>
