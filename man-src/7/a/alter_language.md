---
title: "alter_language(7)"
name: "alter_language"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_language/"
description: "alter_language – change the definition of a procedural language"
---

<p>ALTER_LANGUAGE – change the definition of a procedural language</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER [ PROCEDURAL ] LANGUAGE name RENAME TO new_name
ALTER [ PROCEDURAL ] LANGUAGE name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER LANGUAGE</b> changes the definition of a procedural language. The only functionality is to rename the language or assign a new owner. You must be superuser or owner of the language to use <b>ALTER LANGUAGE</b>.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>Name of a language</p>
<p><i>new_name</i></p>
<p>The new name of the language</p>
<p><i>new_owner</i></p>
<p>The new owner of the language</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER LANGUAGE</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE LANGUAGE (<b><a href="/docs/linux/man/7-create_language/">CREATE_LANGUAGE</a></b>(7)), DROP LANGUAGE (<b><a href="/docs/linux/man/7-drop_language/">DROP_LANGUAGE</a></b>(7))</p>
