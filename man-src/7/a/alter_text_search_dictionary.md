---

title: "alter_text_search_dictionary(7)"
name: "alter_text_search_dictionary"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_text_search_dictionary/"
description: "alter_text_search_dictionary – change the definition of a text search dictionary"
---

<p>ALTER_TEXT_SEARCH_DICTIONARY – change the definition of a text search dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER TEXT SEARCH DICTIONARY name (
    option [ = value ] [, ... ]
)
ALTER TEXT SEARCH DICTIONARY name RENAME TO new_name
ALTER TEXT SEARCH DICTIONARY name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER TEXT SEARCH DICTIONARY name SET SCHEMA new_schema</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER TEXT SEARCH DICTIONARY</b> changes the definition of a text search dictionary. You can change the dictionary's template-specific options, or change the dictionary's name or owner.</p>
<p>You must be the owner of the dictionary to use <b>ALTER TEXT SEARCH DICTIONARY</b>.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing text search dictionary.</p>
<p><i>option</i></p>
<p>The name of a template-specific option to be set for this dictionary.</p>
<p><i>value</i></p>
<p>The new value to use for a template-specific option. If the equal sign and value are omitted, then any previous setting for the option is removed from the dictionary, allowing the default to be used.</p>
<p><i>new_name</i></p>
<p>The new name of the text search dictionary.</p>
<p><i>new_owner</i></p>
<p>The new owner of the text search dictionary.</p>
<p><i>new_schema</i></p>
<p>The new schema for the text search dictionary.</p>
<p>Template-specific options can appear in any order.</p> <h2>EXAMPLES</h2>
<p>The following example command changes the stopword list for a Snowball-based dictionary. Other parameters remain unchanged.</p>
 <pre>ALTER TEXT SEARCH DICTIONARY my_dict ( StopWords = newrussian );</pre> <p>The following example command changes the language option to dutch, and removes the stopword option entirely.</p>
 <pre>ALTER TEXT SEARCH DICTIONARY my_dict ( language = dutch, StopWords );</pre> <p>The following example command “updates” the dictionary's definition without actually changing anything.</p>
 <pre>ALTER TEXT SEARCH DICTIONARY my_dict ( dummy );</pre> <p>(The reason this works is that the option removal code doesn't complain if there is no such option.) This trick is useful when changing configuration files for the dictionary: the <b>ALTER</b> will force existing database sessions to re-read the configuration files, which otherwise they would never do if they had read them earlier.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER TEXT SEARCH DICTIONARY</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE TEXT SEARCH DICTIONARY (<b><a href="/docs/linux/man/7-create_text_search_dictionary/">CREATE_TEXT_SEARCH_DICTIONARY</a></b>(7)), DROP TEXT SEARCH DICTIONARY (<b><a href="/docs/linux/man/7-drop_text_search_dictionary/">DROP_TEXT_SEARCH_DICTIONARY</a></b>(7))</p>
