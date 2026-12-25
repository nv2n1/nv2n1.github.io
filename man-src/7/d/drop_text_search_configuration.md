---
title: "drop_text_search_configuration(7)"
name: "drop_text_search_configuration"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_text_search_configuration/"
description: "drop_text_search_configuration – remove a text search configuration"
---

<p>DROP_TEXT_SEARCH_CONFIGURATION – remove a text search configuration</p> <h2>SYNOPSIS</h2>
<pre><code>DROP TEXT SEARCH CONFIGURATION [ IF EXISTS ] name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP TEXT SEARCH CONFIGURATION</b> drops an existing text search configuration. To execute this command you must be the owner of the configuration.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the text search configuration does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing text search configuration.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the text search configuration, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the text search configuration if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>Remove the text search configuration my_english:</p>
 <pre>DROP TEXT SEARCH CONFIGURATION my_english;</pre> <p>This command will not succeed if there are any existing indexes that reference the configuration in <b>to_tsvector</b> calls. Add CASCADE to drop such indexes along with the text search configuration.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP TEXT SEARCH CONFIGURATION</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER TEXT SEARCH CONFIGURATION (<b><a href="/docs/linux/man/7-alter_text_search_configuration/">ALTER_TEXT_SEARCH_CONFIGURATION</a></b>(7)), CREATE TEXT SEARCH CONFIGURATION (<b><a href="/docs/linux/man/7-create_text_search_configuration/">CREATE_TEXT_SEARCH_CONFIGURATION</a></b>(7))</p>
