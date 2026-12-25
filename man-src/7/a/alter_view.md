---
title: "alter_view(7)"
name: "alter_view"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_view/"
description: "alter_view – change the definition of a view"
---

<p>ALTER_VIEW – change the definition of a view</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER VIEW [ IF EXISTS ] name ALTER [ COLUMN ] column_name SET DEFAULT expression
ALTER VIEW [ IF EXISTS ] name ALTER [ COLUMN ] column_name DROP DEFAULT
ALTER VIEW [ IF EXISTS ] name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER VIEW [ IF EXISTS ] name RENAME [ COLUMN ] column_name TO new_column_name
ALTER VIEW [ IF EXISTS ] name RENAME TO new_name
ALTER VIEW [ IF EXISTS ] name SET SCHEMA new_schema
ALTER VIEW [ IF EXISTS ] name SET ( view_option_name [= view_option_value] [, ... ] )
ALTER VIEW [ IF EXISTS ] name RESET ( view_option_name [, ... ] )</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER VIEW</b> changes various auxiliary properties of a view. (If you want to modify the view's defining query, use <b>CREATE OR REPLACE VIEW</b>.)</p>
<p>You must own the view to use <b>ALTER VIEW</b>. To change a view's schema, you must also have CREATE privilege on the new schema. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the view's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the view. However, a superuser can alter ownership of any view anyway.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing view.</p>
<p><i>column_name</i></p>
<p>Name of an existing column.</p>
<p><i>new_column_name</i></p>
<p>New name for an existing column.</p>
<p>IF EXISTS</p>
<p>Do not throw an error if the view does not exist. A notice is issued in this case.</p>
<p>SET/DROP DEFAULT</p>
<p>These forms set or remove the default value for a column. A view column's default value is substituted into any <b>INSERT</b> or <b>UPDATE</b> command whose target is the view, before applying any rules or triggers for the view. The view's default will therefore take precedence over any default values from underlying relations.</p>
<p><i>new_owner</i></p>
<p>The user name of the new owner of the view.</p>
<p><i>new_name</i></p>
<p>The new name for the view.</p>
<p><i>new_schema</i></p>
<p>The new schema for the view.</p>
<p>SET ( <i>view_option_name</i> [= <i>view_option_value</i>] [, ... ] ) <br/> RESET ( <i>view_option_name</i> [, ... ] )</p>
<p>Sets or resets a view option. Currently supported options are:</p><p>check_option (enum)</p>
<p>Changes the check option of the view. The value must be local or cascaded.</p>
<p>security_barrier (boolean)</p>
<p>Changes the security-barrier property of the view. The value must be a Boolean value, such as true or false.</p>
<p>security_invoker (boolean)</p>
<p>Changes the security-invoker property of the view. The value must be a Boolean value, such as true or false.</p> <h2>NOTES</h2>
<p>For historical reasons, <b>ALTER TABLE</b> can be used with views too; but the only variants of <b>ALTER TABLE</b> that are allowed with views are equivalent to the ones shown above.</p> <h2>EXAMPLES</h2>
<p>To rename the view foo to bar:</p>
 <pre>ALTER VIEW foo RENAME TO bar;</pre> <p>To attach a default column value to an updatable view:</p>
 <pre>CREATE TABLE base_table (id int, ts timestamptz);
CREATE VIEW a_view AS SELECT * FROM base_table;
ALTER VIEW a_view ALTER COLUMN ts SET DEFAULT now();
INSERT INTO base_table(id) VALUES(1);  -- ts will receive a NULL
INSERT INTO a_view(id) VALUES(2);  -- ts will receive the current time</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER VIEW</b> is a PostgreSQL extension of the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE VIEW (<b><a href="/docs/linux/man/7-create_view/">CREATE_VIEW</a></b>(7)), DROP VIEW (<b><a href="/docs/linux/man/7-drop_view/">DROP_VIEW</a></b>(7))</p>
