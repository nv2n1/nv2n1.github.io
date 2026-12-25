---
title: "drop_text_search_template(7)"
name: "drop_text_search_template"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_text_search_template/"
description: "drop_text_search_template – remove a text search template"
---

<p>DROP_TEXT_SEARCH_TEMPLATE – remove a text search template</p> <h2>SYNOPSIS</h2>
<pre><code>DROP TEXT SEARCH TEMPLATE [ IF EXISTS ] name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP TEXT SEARCH TEMPLATE</b> drops an existing text search template. You must be a superuser to use this command.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the text search template does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing text search template.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the text search template, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the text search template if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>Remove the text search template thesaurus:</p>
 <pre>DROP TEXT SEARCH TEMPLATE thesaurus;</pre> <p>This command will not succeed if there are any existing text search dictionaries that use the template. Add CASCADE to drop such dictionaries along with the template.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP TEXT SEARCH TEMPLATE</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER TEXT SEARCH TEMPLATE (<b><a href="/docs/linux/man/7-alter_text_search_template/">ALTER_TEXT_SEARCH_TEMPLATE</a></b>(7)), CREATE TEXT SEARCH TEMPLATE (<b><a href="/docs/linux/man/7-create_text_search_template/">CREATE_TEXT_SEARCH_TEMPLATE</a></b>(7))</p>
