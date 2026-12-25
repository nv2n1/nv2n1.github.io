---
title: "create_text_search_dictionary(7)"
name: "create_text_search_dictionary"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_text_search_dictionary/"
description: "create_text_search_dictionary – define a new text search dictionary"
---

<p>CREATE_TEXT_SEARCH_DICTIONARY – define a new text search dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE TEXT SEARCH DICTIONARY name (
    TEMPLATE = template
    [, option = value [, ... ]]
)</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE TEXT SEARCH DICTIONARY</b> creates a new text search dictionary. A text search dictionary specifies a way of recognizing interesting or uninteresting words for searching. A dictionary depends on a text search template, which specifies the functions that actually perform the work. Typically the dictionary provides some options that control the detailed behavior of the template's functions.</p>
<p>If a schema name is given then the text search dictionary is created in the specified schema. Otherwise it is created in the current schema.</p>
<p>The user who defines a text search dictionary becomes its owner.</p>
<p>Refer to Chapter 12 for further information.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of the text search dictionary to be created. The name can be schema-qualified.</p>
<p><i>template</i></p>
<p>The name of the text search template that will define the basic behavior of this dictionary.</p>
<p><i>option</i></p>
<p>The name of a template-specific option to be set for this dictionary.</p>
<p><i>value</i></p>
<p>The value to use for a template-specific option. If the value is not a simple identifier or number, it must be quoted (but you can always quote it, if you wish).</p>
<p>The options can appear in any order.</p> <h2>EXAMPLES</h2>
<p>The following example command creates a Snowball-based dictionary with a nonstandard list of stop words.</p>
 <pre>CREATE TEXT SEARCH DICTIONARY my_russian (
    template = snowball,
    language = russian,
    stopwords = myrussian
);</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>CREATE TEXT SEARCH DICTIONARY</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER TEXT SEARCH DICTIONARY (<b><a href="/docs/linux/man/7-alter_text_search_dictionary/">ALTER_TEXT_SEARCH_DICTIONARY</a></b>(7)), DROP TEXT SEARCH DICTIONARY (<b><a href="/docs/linux/man/7-drop_text_search_dictionary/">DROP_TEXT_SEARCH_DICTIONARY</a></b>(7))</p>
