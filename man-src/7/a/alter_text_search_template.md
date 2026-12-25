---
title: "alter_text_search_template(7)"
name: "alter_text_search_template"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_text_search_template/"
description: "alter_text_search_template – change the definition of a text search template"
---

<p>ALTER_TEXT_SEARCH_TEMPLATE – change the definition of a text search template</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER TEXT SEARCH TEMPLATE name RENAME TO new_name
ALTER TEXT SEARCH TEMPLATE name SET SCHEMA new_schema</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER TEXT SEARCH TEMPLATE</b> changes the definition of a text search template. Currently, the only supported functionality is to change the template's name.</p>
<p>You must be a superuser to use <b>ALTER TEXT SEARCH TEMPLATE</b>.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing text search template.</p>
<p><i>new_name</i></p>
<p>The new name of the text search template.</p>
<p><i>new_schema</i></p>
<p>The new schema for the text search template.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER TEXT SEARCH TEMPLATE</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE TEXT SEARCH TEMPLATE (<b><a href="/docs/linux/man/7-create_text_search_template/">CREATE_TEXT_SEARCH_TEMPLATE</a></b>(7)), DROP TEXT SEARCH TEMPLATE (<b><a href="/docs/linux/man/7-drop_text_search_template/">DROP_TEXT_SEARCH_TEMPLATE</a></b>(7))</p>
