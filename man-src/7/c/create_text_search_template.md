---
title: "create_text_search_template(7)"
name: "create_text_search_template"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_text_search_template/"
description: "create_text_search_template – define a new text search template"
---

<p>CREATE_TEXT_SEARCH_TEMPLATE – define a new text search template</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE TEXT SEARCH TEMPLATE name (
    [ INIT = init_function , ]
    LEXIZE = lexize_function
)</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE TEXT SEARCH TEMPLATE</b> creates a new text search template. Text search templates define the functions that implement text search dictionaries. A template is not useful by itself, but must be instantiated as a dictionary to be used. The dictionary typically specifies parameters to be given to the template functions.</p>
<p>If a schema name is given then the text search template is created in the specified schema. Otherwise it is created in the current schema.</p>
<p>You must be a superuser to use <b>CREATE TEXT SEARCH TEMPLATE</b>. This restriction is made because an erroneous text search template definition could confuse or even crash the server. The reason for separating templates from dictionaries is that a template encapsulates the “unsafe” aspects of defining a dictionary. The parameters that can be set when defining a dictionary are safe for unprivileged users to set, and so creating a dictionary need not be a privileged operation.</p>
<p>Refer to Chapter 12 for further information.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of the text search template to be created. The name can be schema-qualified.</p>
<p><i>init_function</i></p>
<p>The name of the init function for the template.</p>
<p><i>lexize_function</i></p>
<p>The name of the lexize function for the template.</p>
<p>The function names can be schema-qualified if necessary. Argument types are not given, since the argument list for each type of function is predetermined. The lexize function is required, but the init function is optional.</p>
<p>The arguments can appear in any order, not only the one shown above.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>CREATE TEXT SEARCH TEMPLATE</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER TEXT SEARCH TEMPLATE (<b><a href="/docs/linux/man/7-alter_text_search_template/">ALTER_TEXT_SEARCH_TEMPLATE</a></b>(7)), DROP TEXT SEARCH TEMPLATE (<b><a href="/docs/linux/man/7-drop_text_search_template/">DROP_TEXT_SEARCH_TEMPLATE</a></b>(7))</p>
