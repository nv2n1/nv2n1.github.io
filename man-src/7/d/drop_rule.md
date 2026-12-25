---
title: "drop_rule(7)"
name: "drop_rule"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_rule/"
description: "drop_rule – remove a rewrite rule"
---

<p>DROP_RULE – remove a rewrite rule</p> <h2>SYNOPSIS</h2>
<pre><code>DROP RULE [ IF EXISTS ] name ON table_name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP RULE</b> drops a rewrite rule.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the rule does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of the rule to drop.</p>
<p><i>table_name</i></p>
<p>The name (optionally schema-qualified) of the table or view that the rule applies to.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the rule, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the rule if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>To drop the rewrite rule newrule:</p>
 <pre>DROP RULE newrule ON mytable;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP RULE</b> is a PostgreSQL language extension, as is the entire query rewrite system.</p> <h2>SEE ALSO</h2>
<p>CREATE RULE (<b><a href="/docs/linux/man/7-create_rule/">CREATE_RULE</a></b>(7)), ALTER RULE (<b>ALTER_RULE</b>(7))</p>
