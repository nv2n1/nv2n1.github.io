---
title: "alter_index(7)"
name: "alter_index"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_index/"
description: "alter_index – change the definition of an index"
---

<p>ALTER_INDEX – change the definition of an index</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER INDEX [ IF EXISTS ] name RENAME TO new_name
ALTER INDEX [ IF EXISTS ] name SET TABLESPACE tablespace_name
ALTER INDEX name ATTACH PARTITION index_name
ALTER INDEX name [ NO ] DEPENDS ON EXTENSION extension_name
ALTER INDEX [ IF EXISTS ] name SET ( storage_parameter [= value] [, ... ] )
ALTER INDEX [ IF EXISTS ] name RESET ( storage_parameter [, ... ] )
ALTER INDEX [ IF EXISTS ] name ALTER [ COLUMN ] column_number
    SET STATISTICS integer
ALTER INDEX ALL IN TABLESPACE name [ OWNED BY role_name [, ... ] ]
    SET TABLESPACE new_tablespace [ NOWAIT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER INDEX</b> changes the definition of an existing index. There are several subforms described below. Note that the lock level required may differ for each subform. An ACCESS EXCLUSIVE lock is held unless explicitly noted. When multiple subcommands are listed, the lock held will be the strictest one required from any subcommand.</p>
<p>RENAME</p>
<p>The RENAME form changes the name of the index. If the index is associated with a table constraint (either UNIQUE, PRIMARY KEY, or EXCLUDE), the constraint is renamed as well. There is no effect on the stored data.</p><p>Renaming an index acquires a SHARE UPDATE EXCLUSIVE lock.</p> <p>SET TABLESPACE</p>
<p>This form changes the index's tablespace to the specified tablespace and moves the data file(s) associated with the index to the new tablespace. To change the tablespace of an index, you must own the index and have CREATE privilege on the new tablespace. All indexes in the current database in a tablespace can be moved by using the ALL IN TABLESPACE form, which will lock all indexes to be moved and then move each one. This form also supports OWNED BY, which will only move indexes owned by the roles specified. If the NOWAIT option is specified then the command will fail if it is unable to acquire all of the locks required immediately. Note that system catalogs will not be moved by this command, use <b>ALTER DATABASE</b> or explicit <b>ALTER INDEX</b> invocations instead if desired. See also <b>CREATE TABLESPACE</b>.</p>
<p>ATTACH PARTITION <i>index_name</i></p>
<p>Causes the named index (possibly schema-qualified) to become attached to the altered index. The named index must be on a partition of the table containing the index being altered, and have an equivalent definition. An attached index cannot be dropped by itself, and will automatically be dropped if its parent index is dropped.</p><p>If the named index is already attached to the altered index, the command will attempt to validate the parent index if the parent is currently invalid.</p> <p>DEPENDS ON EXTENSION <i>extension_name</i> <br/> NO DEPENDS ON EXTENSION <i>extension_name</i></p>
<p>This form marks the index as dependent on the extension, or no longer dependent on that extension if NO is specified. An index that's marked as dependent on an extension is automatically dropped when the extension is dropped.</p>
<p>SET ( <i>storage_parameter</i> [= <i>value</i>] [, ... ] )</p>
<p>This form changes one or more index-method-specific storage parameters for the index. See <b>CREATE INDEX</b> for details on the available parameters. Note that the index contents will not be modified immediately by this command; depending on the parameter you might need to rebuild the index with <b>REINDEX</b> to get the desired effects.</p>
<p>RESET ( <i>storage_parameter</i> [, ... ] )</p>
<p>This form resets one or more index-method-specific storage parameters to their defaults. As with SET, a REINDEX might be needed to update the index entirely.</p>
<p>ALTER [ COLUMN ] <i>column_number</i> SET STATISTICS <i>integer</i></p>
<p>This form sets the per-column statistics-gathering target for subsequent <b>ANALYZE</b> operations, though can be used only on index columns that are defined as an expression. Since expressions lack a unique name, we refer to them using the ordinal number of the index column. The target can be set in the range 0 to 10000; alternatively, set it to -1 to revert to using the system default statistics target (default_statistics_target). For more information on the use of statistics by the PostgreSQL query planner, refer to Section 14.2.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the index does not exist. A notice is issued in this case.</p>
<p><i>column_number</i></p>
<p>The ordinal number refers to the ordinal (left-to-right) position of the index column.</p>
<p><i>name</i></p>
<p>The name (possibly schema-qualified) of an existing index to alter.</p>
<p><i>new_name</i></p>
<p>The new name for the index.</p>
<p><i>tablespace_name</i></p>
<p>The tablespace to which the index will be moved.</p>
<p><i>extension_name</i></p>
<p>The name of the extension that the index is to depend on.</p>
<p><i>storage_parameter</i></p>
<p>The name of an index-method-specific storage parameter.</p>
<p><i>value</i></p>
<p>The new value for an index-method-specific storage parameter. This might be a number or a word depending on the parameter.</p> <h2>NOTES</h2>
<p>These operations are also possible using <b>ALTER TABLE</b>. <b>ALTER INDEX</b> is in fact just an alias for the forms of <b>ALTER TABLE</b> that apply to indexes.</p>
<p>There was formerly an <b>ALTER INDEX OWNER</b> variant, but this is now ignored (with a warning). An index cannot have an owner different from its table's owner. Changing the table's owner automatically changes the index as well.</p>
<p>Changing any part of a system catalog index is not permitted.</p> <h2>EXAMPLES</h2>
<p>To rename an existing index:</p>
 <pre>ALTER INDEX distributors RENAME TO suppliers;</pre> <p>To move an index to a different tablespace:</p>
 <pre>ALTER INDEX distributors SET TABLESPACE fasttablespace;</pre> <p>To change an index's fill factor (assuming that the index method supports it):</p>
 <pre>ALTER INDEX distributors SET (fillfactor = 75);
REINDEX INDEX distributors;</pre> <p>Set the statistics-gathering target for an expression index:</p>
 <pre>CREATE INDEX coord_idx ON measured (x, y, (z + t));
ALTER INDEX coord_idx ALTER COLUMN 3 SET STATISTICS 1000;</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER INDEX</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE INDEX (<b><a href="/docs/linux/man/7-create_index/">CREATE_INDEX</a></b>(7)), <b><a href="/docs/linux/man/7-reindex/">REINDEX</a></b>(7)</p>
