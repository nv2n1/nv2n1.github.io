---
title: "ALTER_MATERIALIZED_VIEW(7)"
name: "alter_materialized_view"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_materialized_view/"
description: "alter_materialized_view – change the definition of a materialized view"
---

<p>ALTER_MATERIALIZED_VIEW – change the definition of a materialized view</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER MATERIALIZED VIEW [ IF EXISTS ] name
    action [, ... ]
ALTER MATERIALIZED VIEW name
    [ NO ] DEPENDS ON EXTENSION extension_name
ALTER MATERIALIZED VIEW [ IF EXISTS ] name
    RENAME [ COLUMN ] column_name TO new_column_name
ALTER MATERIALIZED VIEW [ IF EXISTS ] name
    RENAME TO new_name
ALTER MATERIALIZED VIEW [ IF EXISTS ] name
    SET SCHEMA new_schema
ALTER MATERIALIZED VIEW ALL IN TABLESPACE name [ OWNED BY role_name [, ... ] ]
    SET TABLESPACE new_tablespace [ NOWAIT ]
where action is one of:
    ALTER [ COLUMN ] column_name SET STATISTICS integer
    ALTER [ COLUMN ] column_name SET ( attribute_option = value [, ... ] )
    ALTER [ COLUMN ] column_name RESET ( attribute_option [, ... ] )
    ALTER [ COLUMN ] column_name SET STORAGE { PLAIN | EXTERNAL | EXTENDED | MAIN | DEFAULT }
    ALTER [ COLUMN ] column_name SET COMPRESSION compression_method
    CLUSTER ON index_name
    SET WITHOUT CLUSTER
    SET ACCESS METHOD new_access_method
    SET TABLESPACE new_tablespace
    SET ( storage_parameter [= value] [, ... ] )
    RESET ( storage_parameter [, ... ] )
    OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER MATERIALIZED VIEW</b> changes various auxiliary properties of an existing materialized view.</p>
<p>You must own the materialized view to use <b>ALTER MATERIALIZED VIEW</b>. To change a materialized view's schema, you must also have CREATE privilege on the new schema. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the materialized view's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the materialized view. However, a superuser can alter ownership of any view anyway.)</p>
<p>The statement subforms and actions available for <b>ALTER MATERIALIZED VIEW</b> are a subset of those available for <b>ALTER TABLE</b>, and have the same meaning when used for materialized views. See the descriptions for <b>ALTER TABLE</b> for details.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing materialized view.</p>
<p><i>column_name</i></p>
<p>Name of an existing column.</p>
<p><i>extension_name</i></p>
<p>The name of the extension that the materialized view is to depend on (or no longer dependent on, if NO is specified). A materialized view that's marked as dependent on an extension is automatically dropped when the extension is dropped.</p>
<p><i>new_column_name</i></p>
<p>New name for an existing column.</p>
<p><i>new_owner</i></p>
<p>The user name of the new owner of the materialized view.</p>
<p><i>new_name</i></p>
<p>The new name for the materialized view.</p>
<p><i>new_schema</i></p>
<p>The new schema for the materialized view.</p> <h2>EXAMPLES</h2>
<p>To rename the materialized view foo to bar:</p>
 <pre>ALTER MATERIALIZED VIEW foo RENAME TO bar;</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER MATERIALIZED VIEW</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-create_materialized_view/">CREATE_MATERIALIZED_VIEW</a></b>(7)), DROP MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-drop_materialized_view/">DROP_MATERIALIZED_VIEW</a></b>(7)), REFRESH MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-refresh_materialized_view/">REFRESH_MATERIALIZED_VIEW</a></b>(7))</p>
