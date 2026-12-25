---
title: "REFRESH_MATERIALIZED_VIEW(7)"
name: "refresh_materialized_view"
section: "7"
letter: "r"
url: "/docs/linux/man/7-refresh_materialized_view/"
description: "refresh_materialized_view – replace the contents of a materialized view"
---

<p>REFRESH_MATERIALIZED_VIEW – replace the contents of a materialized view</p> <h2>SYNOPSIS</h2>
<pre><code>REFRESH MATERIALIZED VIEW [ CONCURRENTLY ] name
    [ WITH [ NO ] DATA ]</code></pre><h2>DESCRIPTION</h2>
<p><b>REFRESH MATERIALIZED VIEW</b> completely replaces the contents of a materialized view. To execute this command you must have the MAINTAIN privilege on the materialized view. The old contents are discarded. If WITH DATA is specified (or defaults) the backing query is executed to provide the new data, and the materialized view is left in a scannable state. If WITH NO DATA is specified no new data is generated and the materialized view is left in an unscannable state.</p>
<p>CONCURRENTLY and WITH NO DATA may not be specified together.</p> <h2>PARAMETERS</h2>
<p>CONCURRENTLY</p>
<p>Refresh the materialized view without locking out concurrent selects on the materialized view. Without this option a refresh which affects a lot of rows will tend to use fewer resources and complete more quickly, but could block other connections which are trying to read from the materialized view. This option may be faster in cases where a small number of rows are affected.</p><p>This option is only allowed if there is at least one UNIQUE index on the materialized view which uses only column names and includes all rows; that is, it must not be an expression index or include a WHERE clause.</p>
<p>This option can only be used when the materialized view is already populated.</p>
<p>Even with this option only one REFRESH at a time may run against any one materialized view.</p> <p><i>name</i></p>
<p>The name (optionally schema-qualified) of the materialized view to refresh.</p> <h2>NOTES</h2>
<p>If there is an ORDER BY clause in the materialized view's defining query, the original contents of the materialized view will be ordered that way; but <b>REFRESH MATERIALIZED VIEW</b> does not guarantee to preserve that ordering.</p>
<p>While <b>REFRESH MATERIALIZED VIEW</b> is running, the search_path is temporarily changed to pg_catalog, pg_temp.</p> <h2>EXAMPLES</h2>
<p>This command will replace the contents of the materialized view called order_summary using the query from the materialized view's definition, and leave it in a scannable state:</p>
 <pre>REFRESH MATERIALIZED VIEW order_summary;</pre> <p>This command will free storage associated with the materialized view annual_statistics_basis and leave it in an unscannable state:</p>
 <pre>REFRESH MATERIALIZED VIEW annual_statistics_basis WITH NO DATA;</pre> <h2>COMPATIBILITY</h2>
<p><b>REFRESH MATERIALIZED VIEW</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-create_materialized_view/">CREATE_MATERIALIZED_VIEW</a></b>(7)), ALTER MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-alter_materialized_view/">ALTER_MATERIALIZED_VIEW</a></b>(7)), DROP MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-drop_materialized_view/">DROP_MATERIALIZED_VIEW</a></b>(7))</p>
