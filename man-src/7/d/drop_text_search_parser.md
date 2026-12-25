---
title: "drop_text_search_parser(7)"
name: "drop_text_search_parser"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_text_search_parser/"
description: "drop_text_search_parser – remove a text search parser"
---

<p>DROP_TEXT_SEARCH_PARSER – remove a text search parser</p> <h2>SYNOPSIS</h2>
<pre><code>DROP TEXT SEARCH PARSER [ IF EXISTS ] name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP TEXT SEARCH PARSER</b> drops an existing text search parser. You must be a superuser to use this command.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the text search parser does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing text search parser.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the text search parser, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the text search parser if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>Remove the text search parser my_parser:</p>
 <pre>DROP TEXT SEARCH PARSER my_parser;</pre> <p>This command will not succeed if there are any existing text search configurations that use the parser. Add CASCADE to drop such configurations along with the parser.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP TEXT SEARCH PARSER</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER TEXT SEARCH PARSER (<b><a href="/docs/linux/man/7-alter_text_search_parser/">ALTER_TEXT_SEARCH_PARSER</a></b>(7)), CREATE TEXT SEARCH PARSER (<b><a href="/docs/linux/man/7-create_text_search_parser/">CREATE_TEXT_SEARCH_PARSER</a></b>(7))</p>
