---
title: "alter_foreign_table(7)"
name: "alter_foreign_table"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_foreign_table/"
description: "alter_foreign_table – change the definition of a foreign table"
---

<p>ALTER_FOREIGN_TABLE – change the definition of a foreign table</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER FOREIGN TABLE [ IF EXISTS ] [ ONLY ] name [ * ]
    action [, ... ]
ALTER FOREIGN TABLE [ IF EXISTS ] [ ONLY ] name [ * ]
    RENAME [ COLUMN ] column_name TO new_column_name
ALTER FOREIGN TABLE [ IF EXISTS ] name
    RENAME TO new_name
ALTER FOREIGN TABLE [ IF EXISTS ] name
    SET SCHEMA new_schema
where action is one of:
    ADD [ COLUMN ] [ IF NOT EXISTS ] column_name data_type [ COLLATE collation ] [ column_constraint [ ... ] ]
    DROP [ COLUMN ] [ IF EXISTS ] column_name [ RESTRICT | CASCADE ]
    ALTER [ COLUMN ] column_name [ SET DATA ] TYPE data_type [ COLLATE collation ]
    ALTER [ COLUMN ] column_name SET DEFAULT expression
    ALTER [ COLUMN ] column_name DROP DEFAULT
    ALTER [ COLUMN ] column_name { SET | DROP } NOT NULL
    ALTER [ COLUMN ] column_name SET STATISTICS integer
    ALTER [ COLUMN ] column_name SET ( attribute_option = value [, ... ] )
    ALTER [ COLUMN ] column_name RESET ( attribute_option [, ... ] )
    ALTER [ COLUMN ] column_name SET STORAGE { PLAIN | EXTERNAL | EXTENDED | MAIN | DEFAULT }
    ALTER [ COLUMN ] column_name OPTIONS ( [ ADD | SET | DROP ] option ['value'] [, ... ])
    ADD table_constraint [ NOT VALID ]
    VALIDATE CONSTRAINT constraint_name
    DROP CONSTRAINT [ IF EXISTS ]  constraint_name [ RESTRICT | CASCADE ]
    DISABLE TRIGGER [ trigger_name | ALL | USER ]
    ENABLE TRIGGER [ trigger_name | ALL | USER ]
    ENABLE REPLICA TRIGGER trigger_name
    ENABLE ALWAYS TRIGGER trigger_name
    SET WITHOUT OIDS
    INHERIT parent_table
    NO INHERIT parent_table
    OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
    OPTIONS ( [ ADD | SET | DROP ] option ['value'] [, ... ])</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER FOREIGN TABLE</b> changes the definition of an existing foreign table. There are several subforms:</p>
<p>ADD [ COLUMN ] [ IF NOT EXISTS ]</p>
<p>This form adds a new column to the foreign table, using the same syntax as <b>CREATE FOREIGN TABLE</b>. If IF NOT EXISTS is specified and a column already exists with this name, no error is thrown. Unlike the case when adding a column to a regular table, nothing happens to the underlying storage: this action simply declares that some new column is now accessible through the foreign table.</p>
<p>DROP [ COLUMN ] [ IF EXISTS ]</p>
<p>This form drops a column from a foreign table. You will need to say CASCADE if anything outside the table depends on the column; for example, views. If IF EXISTS is specified and the column does not exist, no error is thrown. In this case a notice is issued instead.</p>
<p>SET DATA TYPE</p>
<p>This form changes the type of a column of a foreign table. Again, this has no effect on any underlying storage: this action simply changes the type that PostgreSQL believes the column to have.</p>
<p>SET/DROP DEFAULT</p>
<p>These forms set or remove the default value for a column. Default values only apply in subsequent <b>INSERT</b> or <b>UPDATE</b> commands; they do not cause rows already in the table to change.</p>
<p>SET/DROP NOT NULL</p>
<p>Mark a column as allowing, or not allowing, null values.</p>
<p>SET STATISTICS</p>
<p>This form sets the per-column statistics-gathering target for subsequent <b>ANALYZE</b> operations. See the similar form of <b>ALTER TABLE</b> for more details.</p>
<p>SET ( <i>attribute_option</i> = <i>value</i> [, ... ] ) <br/> RESET ( <i>attribute_option</i> [, ... ] )</p>
<p>This form sets or resets per-attribute options. See the similar form of <b>ALTER TABLE</b> for more details.</p>
<p>SET STORAGE</p>
<p>This form sets the storage mode for a column. See the similar form of <b>ALTER TABLE</b> for more details. Note that the storage mode has no effect unless the table's foreign-data wrapper chooses to pay attention to it.</p>
<p>ADD <i>table_constraint</i> [ NOT VALID ]</p>
<p>This form adds a new constraint to a foreign table, using the same syntax as <b>CREATE FOREIGN TABLE</b>. Currently only CHECK and NOT NULL constraints are supported.</p><p>Unlike the case when adding a constraint to a regular table, nothing is done to verify the constraint is correct; rather, this action simply declares that some new condition should be assumed to hold for all rows in the foreign table. (See the discussion in <b>CREATE FOREIGN TABLE</b>.) If the constraint is marked NOT VALID (allowed only for the CHECK case), then it isn't assumed to hold, but is only recorded for possible future use.</p> <p>VALIDATE CONSTRAINT</p>
<p>This form marks as valid a constraint that was previously marked as NOT VALID. No action is taken to verify the constraint, but future queries will assume that it holds.</p>
<p>DROP CONSTRAINT [ IF EXISTS ]</p>
<p>This form drops the specified constraint on a foreign table. If IF EXISTS is specified and the constraint does not exist, no error is thrown. In this case a notice is issued instead.</p>
<p>DISABLE/ENABLE [ REPLICA | ALWAYS ] TRIGGER</p>
<p>These forms configure the firing of trigger(s) belonging to the foreign table. See the similar form of <b>ALTER TABLE</b> for more details.</p>
<p>SET WITHOUT OIDS</p>
<p>Backward compatibility syntax for removing the oid system column. As oid system columns cannot be added anymore, this never has an effect.</p>
<p>INHERIT <i>parent_table</i></p>
<p>This form adds the target foreign table as a new child of the specified parent table. See the similar form of <b>ALTER TABLE</b> for more details.</p>
<p>NO INHERIT <i>parent_table</i></p>
<p>This form removes the target foreign table from the list of children of the specified parent table.</p>
<p>OWNER</p>
<p>This form changes the owner of the foreign table to the specified user.</p>
<p>OPTIONS ( [ ADD | SET | DROP ] <i>option</i> ['<i>value</i>'] [, ... ] )</p>
<p>Change options for the foreign table or one of its columns. ADD, SET, and DROP specify the action to be performed. ADD is assumed if no operation is explicitly specified. Duplicate option names are not allowed (although it's OK for a table option and a column option to have the same name). Option names and values are also validated using the foreign data wrapper library.</p>
<p>RENAME</p>
<p>The RENAME forms change the name of a foreign table or the name of an individual column in a foreign table.</p>
<p>SET SCHEMA</p>
<p>This form moves the foreign table into another schema.</p>
<p>All the actions except RENAME and SET SCHEMA can be combined into a list of multiple alterations to apply in parallel. For example, it is possible to add several columns and/or alter the type of several columns in a single command.</p>
<p>If the command is written as ALTER FOREIGN TABLE IF EXISTS ... and the foreign table does not exist, no error is thrown. A notice is issued in this case.</p>
<p>You must own the table to use <b>ALTER FOREIGN TABLE</b>. To change the schema of a foreign table, you must also have CREATE privilege on the new schema. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the table's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the table. However, a superuser can alter ownership of any table anyway.) To add a column or alter a column type, you must also have USAGE privilege on the data type.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (possibly schema-qualified) of an existing foreign table to alter. If ONLY is specified before the table name, only that table is altered. If ONLY is not specified, the table and all its descendant tables (if any) are altered. Optionally, * can be specified after the table name to explicitly indicate that descendant tables are included.</p>
<p><i>column_name</i></p>
<p>Name of a new or existing column.</p>
<p><i>new_column_name</i></p>
<p>New name for an existing column.</p>
<p><i>new_name</i></p>
<p>New name for the table.</p>
<p><i>data_type</i></p>
<p>Data type of the new column, or new data type for an existing column.</p>
<p><i>table_constraint</i></p>
<p>New table constraint for the foreign table.</p>
<p><i>constraint_name</i></p>
<p>Name of an existing constraint to drop.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the dropped column or constraint (for example, views referencing the column), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the column or constraint if there are any dependent objects. This is the default behavior.</p>
<p><i>trigger_name</i></p>
<p>Name of a single trigger to disable or enable.</p>
<p>ALL</p>
<p>Disable or enable all triggers belonging to the foreign table. (This requires superuser privilege if any of the triggers are internally generated triggers. The core system does not add such triggers to foreign tables, but add-on code could do so.)</p>
<p>USER</p>
<p>Disable or enable all triggers belonging to the foreign table except for internally generated triggers.</p>
<p><i>parent_table</i></p>
<p>A parent table to associate or de-associate with this foreign table.</p>
<p><i>new_owner</i></p>
<p>The user name of the new owner of the table.</p>
<p><i>new_schema</i></p>
<p>The name of the schema to which the table will be moved.</p> <h2>NOTES</h2>
<p>The key word COLUMN is noise and can be omitted.</p>
<p>Consistency with the foreign server is not checked when a column is added or removed with ADD COLUMN or DROP COLUMN, a NOT NULL or CHECK constraint is added, or a column type is changed with SET DATA TYPE. It is the user's responsibility to ensure that the table definition matches the remote side.</p>
<p>Refer to <b>CREATE FOREIGN TABLE</b> for a further description of valid parameters.</p> <h2>EXAMPLES</h2>
<p>To mark a column as not-null:</p>
 <pre>ALTER FOREIGN TABLE distributors ALTER COLUMN street SET NOT NULL;</pre> <p>To change options of a foreign table:</p>
 <pre>ALTER FOREIGN TABLE myschema.distributors OPTIONS (ADD opt1 'value', SET opt2 'value2', DROP opt3);</pre> <h2>COMPATIBILITY</h2>
<p>The forms ADD, DROP, and SET DATA TYPE conform with the SQL standard. The other forms are PostgreSQL extensions of the SQL standard. Also, the ability to specify more than one manipulation in a single <b>ALTER FOREIGN TABLE</b> command is an extension.</p>
<p><b>ALTER FOREIGN TABLE DROP COLUMN</b> can be used to drop the only column of a foreign table, leaving a zero-column table. This is an extension of SQL, which disallows zero-column foreign tables.</p> <h2>SEE ALSO</h2>
<p>CREATE FOREIGN TABLE (<b><a href="/docs/linux/man/7-create_foreign_table/">CREATE_FOREIGN_TABLE</a></b>(7)), DROP FOREIGN TABLE (<b><a href="/docs/linux/man/7-drop_foreign_table/">DROP_FOREIGN_TABLE</a></b>(7))</p>
