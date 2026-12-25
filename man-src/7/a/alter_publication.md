---
title: "ALTER_PUBLICATION(7)"
name: "alter_publication"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_publication/"
description: "alter_publication – change the definition of a publication"
---

<p>ALTER_PUBLICATION – change the definition of a publication</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER PUBLICATION name ADD publication_object [, ...]
ALTER PUBLICATION name SET publication_object [, ...]
ALTER PUBLICATION name DROP publication_drop_object [, ...]
ALTER PUBLICATION name SET ( publication_parameter [= value] [, ... ] )
ALTER PUBLICATION name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER PUBLICATION name RENAME TO new_name
where publication_object is one of:
    TABLE table_and_columns [, ... ]
    TABLES IN SCHEMA { schema_name | CURRENT_SCHEMA } [, ... ]
and publication_drop_object is one of:
    TABLE [ ONLY ] table_name [ * ] [, ... ]
    TABLES IN SCHEMA { schema_name | CURRENT_SCHEMA } [, ... ]
and table_and_columns is:
    [ ONLY ] table_name [ * ] [ ( column_name [, ... ] ) ] [ WHERE ( expression ) ]</code></pre><h2>DESCRIPTION</h2>
<p>The command <b>ALTER PUBLICATION</b> can change the attributes of a publication.</p>
<p>The first three variants change which tables/schemas are part of the publication. The SET clause will replace the list of tables/schemas in the publication with the specified list; the existing tables/schemas that were present in the publication will be removed. The ADD and DROP clauses will add and remove one or more tables/schemas from the publication. Note that adding tables/schemas to a publication that is already subscribed to will require an ALTER SUBSCRIPTION ... REFRESH PUBLICATION action on the subscribing side in order to become effective. Note also that DROP TABLES IN SCHEMA will not drop any schema tables that were specified using FOR TABLE/ ADD TABLE.</p>
<p>The fourth variant of this command listed in the synopsis can change all of the publication properties specified in CREATE PUBLICATION (<b><a href="/docs/linux/man/7-create_publication/">CREATE_PUBLICATION</a></b>(7)). Properties not mentioned in the command retain their previous settings.</p>
<p>The remaining variants change the owner and the name of the publication.</p>
<p>You must own the publication to use <b>ALTER PUBLICATION</b>. Adding a table to a publication additionally requires owning that table. The ADD TABLES IN SCHEMA and SET TABLES IN SCHEMA to a publication requires the invoking user to be a superuser. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the database. Also, the new owner of a FOR ALL TABLES or FOR TABLES IN SCHEMA publication must be a superuser. However, a superuser can change the ownership of a publication regardless of these restrictions.</p>
<p>Adding/Setting any schema when the publication also publishes a table with a column list, and vice versa is not supported.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of an existing publication whose definition is to be altered.</p>
<p><i>table_name</i></p>
<p>Name of an existing table. If ONLY is specified before the table name, only that table is affected. If ONLY is not specified, the table and all its descendant tables (if any) are affected. Optionally, * can be specified after the table name to explicitly indicate that descendant tables are included.</p><p>Optionally, a column list can be specified. See CREATE PUBLICATION (<b><a href="/docs/linux/man/7-create_publication/">CREATE_PUBLICATION</a></b>(7)) for details. Note that a subscription having several publications in which the same table has been published with different column lists is not supported. See Warning: Combining Column Lists from Multiple Publications for details of potential problems when altering column lists.</p>
<p>If the optional WHERE clause is specified, rows for which the <i>expression</i> evaluates to false or null will not be published. Note that parentheses are required around the expression. The <i>expression</i> is evaluated with the role used for the replication connection.</p> <p><i>schema_name</i></p>
<p>Name of an existing schema.</p>
<p>SET ( <i>publication_parameter</i> [= <i>value</i>] [, ... ] )</p>
<p>This clause alters publication parameters originally set by CREATE PUBLICATION (<b><a href="/docs/linux/man/7-create_publication/">CREATE_PUBLICATION</a></b>(7)). See there for more information.</p>
<p><br/>
<b>Caution</b>
<br/>
Altering the publish_via_partition_root parameter can lead to data loss or duplication at the subscriber because it changes the identity and schema of the published tables. Note this happens only when a partition root table is specified as the replication target.</p><p>This problem can be avoided by refraining from modifying partition leaf tables after the <b>ALTER PUBLICATION ... SET</b> until the <b>ALTER SUBSCRIPTION ... REFRESH PUBLICATION</b> is executed and by only refreshing using the copy_data = off option.</p>
 <p><i>new_owner</i></p>
<p>The user name of the new owner of the publication.</p>
<p><i>new_name</i></p>
<p>The new name for the publication.</p> <h2>EXAMPLES</h2>
<p>Change the publication to publish only deletes and updates:</p>
 <pre>ALTER PUBLICATION noinsert SET (publish = 'update, delete');</pre> <p>Add some tables to the publication:</p>
 <pre>ALTER PUBLICATION mypublication ADD TABLE users (user_id, firstname), departments;</pre> <p>Change the set of columns published for a table:</p>
 <pre>ALTER PUBLICATION mypublication SET TABLE users (user_id, firstname, lastname), TABLE departments;</pre> <p>Add schemas marketing and sales to the publication sales_publication:</p>
 <pre>ALTER PUBLICATION sales_publication ADD TABLES IN SCHEMA marketing, sales;</pre> <p>Add tables users, departments and schema production to the publication production_publication:</p>
 <pre>ALTER PUBLICATION production_publication ADD TABLE users, departments, TABLES IN SCHEMA production;</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER PUBLICATION</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE PUBLICATION (<b><a href="/docs/linux/man/7-create_publication/">CREATE_PUBLICATION</a></b>(7)), DROP PUBLICATION (<b><a href="/docs/linux/man/7-drop_publication/">DROP_PUBLICATION</a></b>(7)), CREATE SUBSCRIPTION (<b><a href="/docs/linux/man/7-create_subscription/">CREATE_SUBSCRIPTION</a></b>(7)), ALTER SUBSCRIPTION (<b><a href="/docs/linux/man/7-alter_subscription/">ALTER_SUBSCRIPTION</a></b>(7))</p>
