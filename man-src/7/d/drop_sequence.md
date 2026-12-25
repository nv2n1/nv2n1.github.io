---
title: "drop_sequence(7)"
name: "drop_sequence"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_sequence/"
description: "drop_sequence – remove a sequence"
---

<p>DROP_SEQUENCE – remove a sequence</p> <h2>SYNOPSIS</h2>
<pre><code>DROP SEQUENCE [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP SEQUENCE</b> removes sequence number generators. A sequence can only be dropped by its owner or a superuser.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the sequence does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of a sequence.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the sequence, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the sequence if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>To remove the sequence serial:</p>
 <pre>DROP SEQUENCE serial;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP SEQUENCE</b> conforms to the SQL standard, except that the standard only allows one sequence to be dropped per command, and apart from the IF EXISTS option, which is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE SEQUENCE (<b><a href="/docs/linux/man/7-create_sequence/">CREATE_SEQUENCE</a></b>(7)), ALTER SEQUENCE (<b><a href="/docs/linux/man/7-alter_sequence/">ALTER_SEQUENCE</a></b>(7))</p>
