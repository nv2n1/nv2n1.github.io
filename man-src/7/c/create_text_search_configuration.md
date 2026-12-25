---
title: "create_text_search_configuration(7)"
name: "create_text_search_configuration"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_text_search_configuration/"
description: "create_text_search_configuration – define a new text search configuration"
---

<p>CREATE_TEXT_SEARCH_CONFIGURATION – define a new text search configuration</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE TEXT SEARCH CONFIGURATION name (
    PARSER = parser_name |
    COPY = source_config
)</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE TEXT SEARCH CONFIGURATION</b> creates a new text search configuration. A text search configuration specifies a text search parser that can divide a string into tokens, plus dictionaries that can be used to determine which tokens are of interest for searching.</p>
<p>If only the parser is specified, then the new text search configuration initially has no mappings from token types to dictionaries, and therefore will ignore all words. Subsequent <b>ALTER TEXT SEARCH CONFIGURATION</b> commands must be used to create mappings to make the configuration useful. Alternatively, an existing text search configuration can be copied.</p>
<p>If a schema name is given then the text search configuration is created in the specified schema. Otherwise it is created in the current schema.</p>
<p>The user who defines a text search configuration becomes its owner.</p>
<p>Refer to Chapter 12 for further information.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of the text search configuration to be created. The name can be schema-qualified.</p>
<p><i>parser_name</i></p>
<p>The name of the text search parser to use for this configuration.</p>
<p><i>source_config</i></p>
<p>The name of an existing text search configuration to copy.</p> <h2>NOTES</h2>
<p>The PARSER and COPY options are mutually exclusive, because when an existing configuration is copied, its parser selection is copied too.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>CREATE TEXT SEARCH CONFIGURATION</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER TEXT SEARCH CONFIGURATION (<b><a href="/docs/linux/man/7-alter_text_search_configuration/">ALTER_TEXT_SEARCH_CONFIGURATION</a></b>(7)), DROP TEXT SEARCH CONFIGURATION (<b><a href="/docs/linux/man/7-drop_text_search_configuration/">DROP_TEXT_SEARCH_CONFIGURATION</a></b>(7))</p>
