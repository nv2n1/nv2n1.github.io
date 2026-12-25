---
title: "drop_domain(7)"
name: "drop_domain"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_domain/"
description: "drop_domain – remove a domain"
---

<p>DROP_DOMAIN – remove a domain</p> <h2>SYNOPSIS</h2>
<pre><code>DROP DOMAIN [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP DOMAIN</b> removes a domain. Only the owner of a domain can remove it.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the domain does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing domain.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the domain (such as table columns), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the domain if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>To remove the domain box:</p>
 <pre>DROP DOMAIN box;</pre> <h2>COMPATIBILITY</h2>
<p>This command conforms to the SQL standard, except for the IF EXISTS option, which is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE DOMAIN (<b><a href="/docs/linux/man/7-create_domain/">CREATE_DOMAIN</a></b>(7)), ALTER DOMAIN (<b><a href="/docs/linux/man/7-alter_domain/">ALTER_DOMAIN</a></b>(7))</p>
