---
title: "drop_language(7)"
name: "drop_language"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_language/"
description: "drop_language – remove a procedural language"
---

<p>DROP_LANGUAGE – remove a procedural language</p> <h2>SYNOPSIS</h2>
<pre><code>DROP [ PROCEDURAL ] LANGUAGE [ IF EXISTS ] name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP LANGUAGE</b> removes the definition of a previously registered procedural language. You must be a superuser or the owner of the language to use <b>DROP LANGUAGE</b>.</p>

<p><br/>
<b>Note</b>
</p><p>As of PostgreSQL 9.1, most procedural languages have been made into “extensions”, and should therefore be removed with <b>DROP EXTENSION</b> not <b>DROP LANGUAGE</b>.</p>
 <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the language does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of an existing procedural language.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the language (such as functions in the language), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the language if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>This command removes the procedural language plsample:</p>
 <pre>DROP LANGUAGE plsample;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP LANGUAGE</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER LANGUAGE (<b><a href="/docs/linux/man/7-alter_language/">ALTER_LANGUAGE</a></b>(7)), CREATE LANGUAGE (<b><a href="/docs/linux/man/7-create_language/">CREATE_LANGUAGE</a></b>(7))</p>
