---
title: "drop_text_search_dictionary(7)"
name: "drop_text_search_dictionary"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_text_search_dictionary/"
description: "drop_text_search_dictionary – remove a text search dictionary"
---

<p>DROP_TEXT_SEARCH_DICTIONARY – remove a text search dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>DROP TEXT SEARCH DICTIONARY [ IF EXISTS ] name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP TEXT SEARCH DICTIONARY</b> drops an existing text search dictionary. To execute this command you must be the owner of the dictionary.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the text search dictionary does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing text search dictionary.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the text search dictionary, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the text search dictionary if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>Remove the text search dictionary english:</p>
 <pre>DROP TEXT SEARCH DICTIONARY english;</pre> <p>This command will not succeed if there are any existing text search configurations that use the dictionary. Add CASCADE to drop such configurations along with the dictionary.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP TEXT SEARCH DICTIONARY</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER TEXT SEARCH DICTIONARY (<b><a href="/docs/linux/man/7-alter_text_search_dictionary/">ALTER_TEXT_SEARCH_DICTIONARY</a></b>(7)), CREATE TEXT SEARCH DICTIONARY (<b><a href="/docs/linux/man/7-create_text_search_dictionary/">CREATE_TEXT_SEARCH_DICTIONARY</a></b>(7))</p>
