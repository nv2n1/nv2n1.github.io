---
title: "tdbc_connection(3)"
name: "tdbc_connection"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdbc_connection/"
description: "tdbc::connection – TDBC connection object"
---

<p>tdbc::connection – TDBC connection object</p> <h2>SYNOPSIS</h2>
<pre><code>package require tdbc 1.0
package require tdbc::driver version
tdbc::driver::connection create db ?-option value...?
db configure ?-option value...?
db close
db foreignkeys ?-primary tableName? ?-foreign tableName?
db prepare sql-code
db preparecall call
db primarykeys tableName
db statements
db resultsets
db tables ?pattern?
db columns table ?pattern?
db begintransaction
db commit
db rollback
db transaction script</code></pre><p>db allrows ?-as lists|dicts? ?-columnsvariable name? ?--? sql-code ?dictionary? db foreach ?-as lists|dicts? ?-columnsvariable name? ?--? varName sqlcode ?dictionary? script</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Every database driver for TDBC (Tcl DataBase Connectivity) implements a <i>connection</i> object that represents a connection to a database. By convention, this object is created by the command, <b>tdbc::</b><i>driver</i><b>::connection create</b>. This command accepts the name of a Tcl command that will represent the connection and a possible set of options (see <b>CONFIGURATION</b> <b>OPTIONS</b>). It establishes a connection to the database and returns the name of the newly-created Tcl command.</p>
<p>The <b>configure</b> object command on a database connection, if presented with no arguments, returns a list of alternating keywords and values representing the connection's current configuration. If presented with a single argument <i>-option</i>, it returns the configured value of the given option. Otherwise, it must be given an even number of arguments which are alternating options and values. The specified options receive the specified values, and nothing is returned.</p>
<p>The <b>close</b> object command on a database connection closes the connection. All active statements and result sets on the connection are closed. Any uncommitted transaction is rolled back. The object command is deleted.</p>
<p>The <b>prepare</b> object command on a database connection prepares a SQL statement for execution. The <i>sql-code</i> argument must contain a single SQL statement to be executed. Bound variables may be included. The return value is a newly-created Tcl command that represents the statement. See <b>tdbc::statement</b> for more detailed discussion of the SQL accepted by the <b>prepare</b> object command and the interface accepted by a statement.</p>
<p>On a database connection where the underlying database and driver support stored procedures, the <b>preparecall</b> object command prepares a call to a stored procedure for execution. The syntax of the stored procedure call is:</p>
<p>?<i>resultvar</i> =? <i>procname</i>(?<i>arg</i> ?, <i>arg</i>...?)</p>
<p>The return value is a newly-created Tcl command that represents the statement. See <b>tdbc::statement</b> for the interface accepted by a statement.</p>
<p>The <b>statements</b> object command returns a list of statements that have been created by <b>prepare</b> and <b>preparecall</b> statements against the given connection and have not yet been closed.</p>
<p>The <b>resultsets</b> object command returns a list of result sets that have been obtained by executing statements prepared using the given connection and not yet closed.</p>
<p>The <b>tables</b> object command allows the program to query the connection for the names of tables that exist in the database. The optional <i>pattern</i> parameter is a pattern to match the name of a table. It may contain the SQL wild-card characters '<b>%</b>' and and whose values are subdictionaries. See the documentation for the individual database driver for the interpretation of the values.</p>
<p>The <b>columns</b> object command allows the program to query the connection for the names of columns that exist in a given table. The optional <b>pattern</b> parameter is a pattern to match the name of a column. It may contain the SQL wild-card characters '<b>%</b>' and and whose values are dictionaries. Each of the subdictionaries will contain at least the following keys and values (and may contain others whose usage is determined by a specific database driver).</p>
<dl> 
<dt><b>type</b></dt> 
<dd>Contains the data type of the column, and will generally be chosen from the set, <b>bigint</b>, <b>binary</b>, <b>bit</b>, <b>char</b>, <b>date</b>, <b>decimal</b>, <b>double</b>, <b>float</b>, <b>integer</b>, <b>longvarbinary</b>, <b>longvarchar</b>, <b>numeric</b>, <b>real</b>, <b>time</b>, <b>timestamp</b>, <b>smallint</b>, <b>tinyint</b>, <b>varbinary</b>, and <b>varchar</b>. (If the column has a type that cannot be represented as one of the above, <b>type</b> will contain a driver-dependent description of the type.)</dd> 
<dt><b>precision</b></dt> 
<dd>Contains the precision of the column in bits, decimal digits, or the width in characters, according to the type.</dd> 
<dt><b>scale</b></dt> 
<dd>Contains the scale of the column (the number of digits after the radix point), for types that support the concept.</dd> 
<dt><b>nullable</b></dt> 
<dd>Contains 1 if the column can contain NULL values, and 0 otherwise.</dd>
</dl>
<p>The <b>primarykeys</b> object command allows the program to query the connection for the primary keys belonging to a given table. The <i>tableName</i> parameter identifies the table being interrogated. The result is a list of dictionaries enumerating the keys (in a similar format to the list returned by <i>$connection</i> <b>allrows -as dicts</b>). The keys of the dictionary may include at least the following. Values that are NULL or meaningless in a given database are omitted.</p>
<dl> 
<dt><b>tableCatalog</b></dt> 
<dd>Name of the catalog in which the table appears.</dd> 
<dt><b>tableSchema</b></dt> 
<dd>Name of the schema in which the table appears.</dd> 
<dt><b>tableName</b></dt> 
<dd>Name of the table owning the primary key.</dd> 
<dt><b>constraintCatalog</b></dt> 
<dd>Name of the catalog in which the primary key constraint appears. In some database systems, this may not be the same as the table's catalog.</dd> 
<dt><b>constraintSchema</b></dt> 
<dd>Name of the schema in which the primary key constraint appears. In some database systems, this may not be the same as the table's schema.</dd> 
<dt><b>constraintName</b></dt> 
<dd>Name of the primary key constraint,</dd> 
<dt><b>columnName</b></dt> 
<dd>Name of a column that is a member of the primary key.</dd> 
<dt><b>ordinalPosition</b></dt> 
<dd>Ordinal position of the column within the primary key.</dd>
</dl>
<p>To these columns may be added additional ones that are specific to a particular database system.</p>
<p>The <b>foreignkeys</b> object command allows the program to query the connection for foreign key relationships that apply to a particular table. The relationships may be constrained to the keys that appear in a particular table (<b>-foreign</b> <i>tableName</i>), the keys that refer to a particular table (<b>-primary</b> <i>tableName</i>), or both. At least one of <b>-primary</b> and <b>-foreign</b> should be specified, although some drivers will enumerate all foreign keys in the current catalog if both options are omitted. The result of the <b>foreignkeys</b> object command is a list of dictionaries, with one list element per key (in a similar format to the list returned by <i>$connection</i> <b>allrows -as dicts</b>). The keys of the dictionary may include at least the following. Values that are NULL or meaningless in a given database are omitted.</p>
<dl> 
<dt><b>foreignConstraintCatalog</b></dt> 
<dd>Catalog in which the foreign key constraint appears.</dd> 
<dt><b>foreignConstraintSchema</b></dt> 
<dd>Schema in which the foreign key constraint appears.</dd> 
<dt><b>foreignConstraintName</b></dt> 
<dd>Name of the foreign key constraint.</dd> 
<dt><b>primaryConstraintCatalog</b></dt> 
<dd>Catalog holding the primary key constraint (or unique key constraint) on the column to which the foreign key refers.</dd> 
<dt><b>primaryConstraintSchema</b></dt> 
<dd>Schema holding the primary key constraint (or unique key constraint) on the column to which the foreign key refers.</dd> 
<dt><b>primaryConstraintName</b></dt> 
<dd>Name of the primary key constraint (or unique key constraint) on the column to which the foreign key refers.</dd> 
<dt><b>updateAction</b></dt> 
<dd>Action to take when an UPDATE statement invalidates the constraint. The value will be <b>CASCADE</b>, <b>SET DEFAULT</b>, <b>SET NULL</b>, <b>RESTRICT</b>, or <b>NO ACTION</b>.</dd> 
<dt><b>deleteAction</b></dt> 
<dd>Action to take when a DELETE statement invalidates the constraint. The value will be <b>CASCADE</b>, <b>SET DEFAULT</b>, <b>SET NULL</b>, <b>RESTRICT</b>, or <b>NO ACTION</b>.</dd> 
<dt><b>primaryCatalog</b></dt> 
<dd>Catalog name in which the primary table (the one to which the foreign key refers) appears.</dd> 
<dt><b>primarySchema</b></dt> 
<dd>Schema name in which the primary table (the one to which the foreign key refers) appears.</dd> 
<dt><b>primaryTable</b></dt> 
<dd>Table name of the primary table (the one to which the foreign key refers).</dd> 
<dt><b>primaryColumn</b></dt> 
<dd>Name of the column to which the foreign key refers.</dd> 
<dt><b>foreignCatalog</b></dt> 
<dd>Name of the catalog in which the table containing the foreign key appears.</dd> 
<dt><b>foreignSchema</b></dt> 
<dd>Name of the schema in which the table containing the foreign key appears.</dd> 
<dt><b>foreignTable</b></dt> 
<dd>Name of the table containing the foreign key.</dd> 
<dt><b>foreignColumn</b></dt> 
<dd>Name of the column appearing in the foreign key.</dd> 
<dt><b>ordinalPosition</b></dt> 
<dd>Position of the column in the foreign key, if the key is a compound key.</dd>
</dl>
<p>The <b>begintransaction</b> object command on a database connection begins a transaction on the database. If the underlying database does not support atomic, consistent, isolated, durable transactions, the <b>begintransaction</b> object command returns an error reporting the fact. Similarly, if multiple <b>begintransaction</b> commands are executed withough an intervening <b>commit</b> or <b>rollback</b> command, an error is returned unless the underlying database supports nested transactions.</p>
<p>The <b>commit</b> object command on a database connection ends the most recent transaction started by <b>begintransaction</b> and commits changes to the database.</p>
<p>The <b>rollback</b> object command on a database connection rolls back the most recent transaction started by <b>begintransaction</b>. The state of the database is as if nothing happened during the transaction.</p>
<p>The <b>transaction</b> object command on a database connection presents a simple way of bundling a database transaction. It begins a transaction, and evaluates the supplied <i>script</i> argument as a Tcl script in the caller's scope. If <i>script</i> terminates normally, or by <b>break</b>, <b>continue</b>, or <b>return</b>, the transaction is committed (and any action requested by <b>break</b>, <b>continue</b>, or <b>return</b> takes place). If the commit fails for any reason, the error in the commit is treated as an error in the <i>script</i>. In the case of an error in <i>script</i> or in the commit, the transaction is rolled back and the error is rethrown. Any nonstandard return code from the script causes the transaction to be rolled back and then is rethrown.</p>
<p>The <b>allrows</b> object command prepares a SQL statement (given by the <i>sql-code</i> parameter) to execute against the database. It then executes it (see <b>tdbc::statement</b> for details) with the optional <i>dictionary</i> parameter giving bind variables. Finally, it uses the <i>allrows</i> object command on the result set (see <b>tdbc::resultset</b>) to construct a list of the results. Finally, both result set and statement are closed. The return value is the list of results.</p>
<p>The <b>foreach</b> object command prepares a SQL statement (given by the <i>sql-code</i> parameter) to execute against the database. It then executes it (see <b>tdbc::statement</b> for details) with the optional <i>dictionary</i> parameter giving bind variables. Finally, it uses the <i>foreach</i> object command on the result set (see <b>tdbc::resultset</b>) to evaluate the given <i>script</i> for each row of the results. Finally, both result set and statement are closed, even if the given <i>script</i> results in a <b>return</b>, an error, or an unusual return code.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>The configuration options accepted when the connection is created and on the connection's <b>configure</b> object command include the following, and may include others specific to a database driver.</p>
<dl> 
<dt><b>-encoding </b><i>name</i></dt> 
<dd>Specifies the encoding to be used in connecting to the database. The <i>name</i> should be one of the names accepted by the <b>encoding</b> command. This option is usually unnecessary; most database drivers can figure out the encoding in use by themselves.</dd> 
<dt><b>-isolation </b><i>level</i></dt> 
<dd>Specifies the transaction isolation level needed for transactions on the database. The acceptable values for <i>level</i> are shown under <b>TRANSACTION ISOLATION LEVELS</b>.</dd> 
<dt><b>-timeout </b><i>ms</i></dt> 
<dd>Specifies the maximum time to wait for a an operation database engine before reporting an error to the caller. The <i>ms</i> argument gives the maximum time in milliseconds. A value of zero (the default) specifies that the calling process is to wait indefinitely for database operations.</dd> 
<dt><b>-readonly </b><i>flag</i></dt> 
<dd>Specifies that the connection will not modify the database (if the Boolean parameter <i>flag</i> is true), or that it may modify the database (if <i>flag</i> is false). If <i>flag</i> is true, this option may have the effect of raising the transaction isolation level to <i>readonly</i>.</dd>
</dl> <h3>TRANSACTION ISOLATION LEVELS</h3>
<p>The acceptable values for the <b>-isolation</b> configuration option are as follows:</p>
<dl> 
<dt><b>readuncommitted</b></dt> 
<dd>Allows the transaction to read &quot;dirty&quot;, that is, uncommitted data. This isolation level may compromise data integrity, does not guarantee that foreign keys or uniqueness constraints are satisfied, and in general does not guarantee data consistency.</dd> 
<dt><b>readcommitted</b></dt> 
<dd>Forbids the transaction from reading &quot;dirty&quot; data, but does not guarantee repeatable reads; if a transaction reads a row of a database at a given time, there is no guarantee that the same row will be available at a later time in the same transaction.</dd> 
<dt><b>repeatableread</b></dt> 
<dd>Guarantees that any row of the database, once read, will have the same values for the life of a transaction. Still permits &quot;phantom reads&quot; (that is, newly-added rows appearing if a table is queried a second time).</dd> 
<dt><b>serializable</b></dt> 
<dd>The most restrictive (and most expensive) level of transaction isolation. Any query to the database, if repeated, will return precisely the same results for the life of the transaction, exactly as if the transaction is the only user of the database.</dd> 
<dt><b>readonly</b></dt> 
<dd>Behaves like <b>serializable</b> in that the only results visible to the transaction are those that were committed prior to the start of the transaction, but forbids the transaction from modifying the database.</dd>
</dl>
<p>A database that does not implement one of these isolation levels will instead use the next more restrictive isolation level. If the given level of isolation cannot be obtained, the database interface throws an error reporting the fact. The default isolation level is <b>readcommitted</b>.</p>
<p>A script should not the isolation level when a transaction is in progress.</p> <h2>SEE ALSO</h2>
<p>encoding(3tcl), tdbc(3tcl), tdbc::resultset(3tcl), tdbc::statement(3tcl), tdbc::tokenize(3tcl)</p> <h2>KEYWORDS</h2>
<p>TDBC, SQL, database, connectivity, connection, resultset, statement</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008 by Kevin B. Kenny.</p>
