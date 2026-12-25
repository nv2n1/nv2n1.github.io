---
title: "DROP_MATERIALIZED_VIEW(7)"
name: "drop_materialized_view"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_materialized_view/"
description: "drop_materialized_view – remove a materialized view"
---

<p>DROP_MATERIALIZED_VIEW – remove a materialized view</p> <h2>SYNOPSIS</h2>
<pre><code>DROP MATERIALIZED VIEW [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP MATERIALIZED VIEW</b> drops an existing materialized view. To execute this command you must be the owner of the materialized view.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the materialized view does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of the materialized view to remove.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the materialized view (such as other materialized views, or regular views), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the materialized view if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>This command will remove the materialized view called order_summary:</p>
 <pre>DROP MATERIALIZED VIEW order_summary;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP MATERIALIZED VIEW</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-create_materialized_view/">CREATE_MATERIALIZED_VIEW</a></b>(7)), ALTER MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-alter_materialized_view/">ALTER_MATERIALIZED_VIEW</a></b>(7)), REFRESH MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-refresh_materialized_view/">REFRESH_MATERIALIZED_VIEW</a></b>(7))</p>
