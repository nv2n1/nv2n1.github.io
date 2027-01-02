---
title: "Jifty::DBI::Handle(3)"
name: "jifty-dbi-handle"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-handle/"
description: "Jifty::DBI::Handle – Perl extension which is a generic DBI handle"
---

<p>Jifty::DBI::Handle – Perl extension which is a generic DBI handle</p> <h2>SYNOPSIS</h2>
<pre><code>  use Jifty::DBI::Handle;
  my $handle = Jifty::DBI::Handle-&gt;new();
  $handle-&gt;connect( driver =&gt; 'mysql',
                    database =&gt; 'dbname',
                    host =&gt; 'hostname',
                    user =&gt; 'dbuser',
                    password =&gt; 'dbpassword');
  # now $handle isa Jifty::DBI::Handle::mysql</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper for DBI handles that can also perform a number of additional functions.</p> <h3>new</h3>
<p>Generic constructor</p> <h3>connect PARAMHASH</h3>
<p>Takes a paramhash and connects to your DBI datasource, with the keys &quot;driver&quot;, &quot;database&quot;, &quot;host&quot;, &quot;user&quot; and &quot;password&quot;.</p>
<p>If you created the handle with <br/> Jifty::DBI::Handle-&gt;new and there is a Jifty::DBI::Handle::(Driver) subclass for the driver you have chosen, the handle will be automatically &quot;upgraded&quot; into that subclass.</p>
<p>If there is an error, an exception will be thrown. If a connection has already been established and is still active, &quot;undef&quot; will be returned (which is not an error). Otherwise, if a new connection is made, a true value will be returned.</p> <h3>_upgrade_handle DRIVER</h3>
<p>This private internal method turns a plain Jifty::DBI::Handle into one of the standard driver-specific subclasses.</p> <h3>build_dsn PARAMHASH</h3>
<p>Builds a dsn suitable for handing to DBI-&gt;connect.</p>
<p>Mandatory arguments:</p>
<dl> 
<dt>driver</dt> 
 
<dt>database</dt> 

</dl>
<p>Optional arguments:</p>
<dl> 
<dt>host</dt> 
 
<dt>port</dt> 
 
<dt>sid</dt> 
 
<dt>requiressl</dt> 
 
<dt>and anything else your DBD lets you pass in</dt> 

</dl> <h3>dsn</h3>
<p>Returns the dsn for this database connection.</p> <h3>raise_error [MODE]</h3>
<p>Turns on the Database Handle's RaiseError attribute.</p> <h3>print_error [MODE]</h3>
<p>Turns on the Database Handle's PrintError attribute.</p> <h3>log MESSAGE</h3>
<p>Takes a single argument, a message to log.</p>
<p>Currently prints that message to STDERR</p> <h3>log_sql_statements BOOL</h3>
<p>Takes a boolean argument. If the boolean is true, it will log all SQL statements, as well as their invocation times and execution times.</p>
<p>Returns whether we're currently logging or not as a boolean</p> <h3>log_sql_hook NAME [, CODE]</h3>
<p>Used in instrumenting the SQL logging. You can use this to, for example, get a stack trace for each query (so you can find out where the query is being made). The name is required so that multiple hooks can be installed, and inspected, by name.</p>
<p>The coderef is run in scalar context and (currently) receives no arguments.</p>
<p>If you don't pass CODE in, then the coderef currently assigned under NAME is returned.</p> <h3>_log_sql_statement STATEMENT DURATION BINDINGS</h3>
<p>add an SQL statement to our query log</p> <h3>clear_sql_statement_log</h3>
<p>Clears out the SQL statement log.</p> <h3>sql_statement_log</h3>
<p>Returns the current SQL statement log as an array of arrays. Each entry is a list of:</p>
<p>(Time, Statement, [Bindings], Duration, {HookResults})</p>
<p>Bindings is an arrayref of the values of any placeholders. HookResults is a hashref keyed by hook name.</p> <h3>auto_commit [MODE]</h3>
<p>Turns on the Database Handle's Autocommit attribute.</p> <h3>disconnect</h3>
<p>disconnect from your DBI datasource</p> <h3>dbh [HANDLE]</h3>
<p>Return the current DBI handle. If we're handed a parameter, make the database handle that.</p> <h3>delete $table_NAME @KEY_VALUE_PAIRS</h3>
<p>Takes a table name and a set of key-value pairs in an array. splits the key value pairs, constructs an DELETE statement and performs the delete. Returns the row_id of this row.</p> <h3>insert $table_NAME @KEY_VALUE_PAIRS</h3>
<p>Takes a table name and a set of key-value pairs in an array. splits the key value pairs, constructs an INSERT statement and performs the insert. Returns the row_id of this row.</p> <h3>update_record_value</h3>
<p>Takes a hash with columns: &quot;table&quot;, &quot;column&quot;, &quot;value&quot;, &quot;primary_keys&quot;, and &quot;is_sql_function&quot;. The first two should be obvious; &quot;value&quot; is where you set the new value you want the column to have. The &quot;primary_keys&quot; column should be the lvalue of <b>Jifty::DBI::Record::PrimaryKeys()</b>. Finally , &quot;is_sql_function&quot; is set when the Value is a SQL function. For example, you might have &quot;value =&gt; 'PASSWORD(string)'&quot;, by setting &quot;is_sql_function&quot; to true, that string will be inserted into the query directly rather then as a binding.</p> <h3>update_table_value table COLUMN NEW_value RECORD_ID IS_SQL</h3>
<p>Update column COLUMN of table table where the record id = RECORD_ID.</p>
<p>If IS_SQL is set, don't quote the NEW_VALUE.</p> <h3>simple_query QUERY_STRING, [ BIND_VALUE, ... ]</h3>
<p>Execute the SQL string specified in QUERY_STRING</p> <h3>fetch_result QUERY, [ BIND_VALUE, ... ]</h3>
<p>Takes a SELECT query as a string, along with an array of BIND_VALUEs If the select succeeds, returns the first row as an array. Otherwise, returns a Class::ResturnValue object with the failure loaded up.</p> <h3>blob_params COLUMN_NAME COLUMN_TYPE</h3>
<p>Returns a hash ref for the bind_param call to identify BLOB types used by the current database for a particular column type.</p> <h3>database_version</h3>
<p>Returns the database's version.</p>
<p>If argument &quot;short&quot; is true returns short variant, in other case returns whatever database handle/driver returns. By default returns short version, e.g. 4.1.23 or &quot;8.0-rc4&quot;.</p>
<p>Returns empty string on error or if database couldn't return version.</p>
<p>The base implementation uses a &quot;SELECT VERSION()&quot;</p> <h3>case_sensitive</h3>
<p>Returns 1 if the current database's searches are case sensitive by default Returns undef otherwise</p> <h3>_make_clause_case_insensitive column operator VALUE</h3>
<p>Takes a column, operator and value. performs the magic necessary to make your database treat this clause as case insensitive.</p>
<p>Returns a column operator value triple.</p> <h3>quote_value VALUE</h3>
<p>Calls the database's &quot;quote&quot; in DBD method and returns the result. Additionally, turns on perl's utf8 flag if the returned content is UTF8.</p> <h3>begin_transaction</h3>
<p>Tells Jifty::DBI to begin a new SQL transaction. This will temporarily suspend Autocommit mode.</p>
<p>Emulates nested transactions, by keeping a transaction stack depth.</p> <h3>commit</h3>
<p>Tells Jifty::DBI to commit the current SQL transaction. This will turn Autocommit mode back on.</p> <h3>rollback [FORCE]</h3>
<p>Tells Jifty::DBI to abort the current SQL transaction. This will turn Autocommit mode back on.</p>
<p>If this method is passed a true argument, stack depth is blown away and the outermost transaction is rolled back</p> <h3>force_rollback</h3>
<p>Force the handle to rollback. Whether or not we're deep in nested transactions</p> <h3>transaction_depth</h3>
<p>Return the current depth of the faked nested transaction stack.</p> <h3>apply_limits STATEMENTREF ROWS_PER_PAGE FIRST_ROW</h3>
<p>takes an SQL SELECT statement and massages it to return ROWS_PER_PAGE starting with FIRST_ROW;</p> <h3>join { Paramhash }</h3>
<p>Takes a paramhash of everything Jifty::DBI::Collection's &quot;join&quot; method takes, plus a parameter called &quot;collection&quot; that contains a ref to a Jifty::DBI::Collection object'.</p>
<p>This performs the join.</p> <h3>may_be_null</h3>
<p>Takes a &quot;collection&quot; and &quot;alias&quot; in a hash and returns true if restrictions of the query allow NULLs in a table joined with the alias, otherwise returns false value which means that you can use normal join instead of left for the aliased table.</p>
<p>Works only for queries have been built with &quot;join&quot; in Jifty::DBI::Collection and &quot;limit&quot; in Jifty::DBI::Collection methods, for other cases return true value to avoid fault optimizations.</p> <h3>distinct_query STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</p> <h3>distinct_count STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</p> <h3>canonical_true</h3>
<p>This returns the canonical true value for this database. For example, in SQLite it is 1 but in Postgres it is 't'.</p>
<p>The default is 1.</p> <h3>canonical_false</h3>
<p>This returns the canonical false value for this database. For example, in SQLite it is 0 but in Postgres it is 'f'.</p>
<p>The default is 0.</p> <h3>Schema manipulation methods</h3>
<p><i>rename_column</i></p>
<p>Rename a column in a table. Takes 'table', 'column' and new name in 'to'.</p>
<p><i>rename_table</i></p>
<p>Renames a table in the DB. Takes 'table' and new name of it in 'to'.</p> <h3>supported_drivers</h3>
<p>Returns a list of the drivers Jifty::DBI supports.</p> <h3>available_drivers</h3>
<p>Returns a list of the available drivers based on the presence of &quot;DBD::*&quot; modules.</p> <h3>is_available_driver</h3>
<p>Returns a boolean indicating whether the provided driver is available.</p> <h3>DESTROY</h3>
<p>When we get rid of the Jifty::DBI::Handle, we need to disconnect from the database</p> <h2>DIAGNOSIS</h2>
<p>Setting &quot;JIFTY_DBQUERY_CALLER&quot; environment variable will make Jifty::DBI dump the caller for the SQL queries matching it. See also &quot;DBI&quot; about setting &quot;DBI_PROFILE&quot;.</p> <h2>AUTHOR</h2>
<p>Jesse Vincent, &lt;jesse@bestpractical.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Jifty::DBI</p>
