---
title: "ALTER_RULE(7)"
name: "alter_rule"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_rule/"
description: "alter_rule – change the definition of a rule"
---

<p>ALTER_RULE – change the definition of a rule</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER RULE name ON table_name RENAME TO new_name</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER RULE</b> changes properties of an existing rule. Currently, the only available action is to change the rule's name.</p>
<p>To use <b>ALTER RULE</b>, you must own the table or view that the rule applies to.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of an existing rule to alter.</p>
<p><i>table_name</i></p>
<p>The name (optionally schema-qualified) of the table or view that the rule applies to.</p>
<p><i>new_name</i></p>
<p>The new name for the rule.</p> <h2>EXAMPLES</h2>
<p>To rename an existing rule:</p>
 <pre>ALTER RULE notify_all ON emp RENAME TO notify_me;</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER RULE</b> is a PostgreSQL language extension, as is the entire query rewrite system.</p> <h2>SEE ALSO</h2>
<p>CREATE RULE (<b><a href="/docs/linux/man/7-create_rule/">CREATE_RULE</a></b>(7)), DROP RULE (<b><a href="/docs/linux/man/7-drop_rule/">DROP_RULE</a></b>(7))</p>
