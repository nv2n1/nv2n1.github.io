---
title: "DBIx::SearchBuilder::Handle(3)"
name: "dbix-searchbuilder-handle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-handle/"
description: "DBIx::SearchBuilder::Handle – Perl extension which is a generic DBI handle"
---

<p>DBIx::SearchBuilder::Handle – Perl extension which is a generic DBI handle</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::SearchBuilder::Handle;
  my $handle = DBIx::SearchBuilder::Handle-&gt;new();
  $handle-&gt;Connect( Driver =&gt; 'mysql',
                    Database =&gt; 'dbname',
                    Host =&gt; 'hostname',
                    User =&gt; 'dbuser',
                    Password =&gt; 'dbpassword');
  # now $handle isa DBIx::SearchBuilder::Handle::mysql</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper for DBI handles that can also perform a number of additional functions.</p> <h3>new</h3>
<p>Generic constructor</p> <h3>Connect PARAMHASH: Driver, Database, Host, User, Password, QuoteTableNames</h3>
<p>Takes a paramhash and connects to your DBI datasource.</p>
<p>You should _always_ set</p>

<pre>     DisconnectHandleOnDestroy =&gt; 1
</pre>
<p>unless you have a legacy app like RT2 or RT 3.0.{0,1,2} that depends on the broken behaviour.</p>
<p>If you created the handle with <br/> DBIx::SearchBuilder::Handle-&gt;new and there is a DBIx::SearchBuilder::Handle::(Driver) subclass for the driver you have chosen, the handle will be automatically &quot;upgraded&quot; into that subclass.</p>
<p>QuoteTableNames option will force all table names to be quoted if the driver subclass has a method for quoting implemented. The mysql subclass will detect mysql version 8 and set the flag.</p> <h3>_UpgradeHandle DRIVER</h3>
<p>This private internal method turns a plain DBIx::SearchBuilder::Handle into one of the standard driver-specific subclasses.</p> <h3>BuildDSN PARAMHASH</h3>
<p>Takes a bunch of parameters:</p>
<p>Required: Driver, Database, Optional: Host, Port and RequireSSL</p>
<p>Builds a DSN suitable for a DBI connection</p> <h3>DSN</h3>
<p>Returns the DSN for this database connection.</p> <h3>RaiseError [MODE]</h3>
<p>Turns on the Database Handle's RaiseError attribute.</p> <h3>PrintError [MODE]</h3>
<p>Turns on the Database Handle's PrintError attribute.</p> <h3>LogSQLStatements BOOL</h3>
<p>Takes a boolean argument. If the boolean is true, SearchBuilder will log all SQL statements, as well as their invocation times and execution times.</p>
<p>Returns whether we're currently logging or not as a boolean</p> <h3>_LogSQLStatement STATEMENT DURATION</h3>
<p>Add an SQL statement to our query log</p> <h3>ClearSQLStatementLog</h3>
<p>Clears out the SQL statement log.</p> <h3>SQLStatementLog</h3>
<p>Returns the current SQL statement log as an array of arrays. Each entry is a triple of</p>
<p>(Time, Statement, Duration)</p> <h3>AutoCommit [MODE]</h3>
<p>Turns on the Database Handle's AutoCommit attribute.</p> <h3>Disconnect</h3>
<p>Disconnect from your DBI datasource</p> <h3>dbh [HANDLE]</h3>
<p>Return the current DBI handle. If we're handed a parameter, make the database handle that.</p> <h3>Insert $TABLE_NAME @KEY_VALUE_PAIRS</h3>
<p>Takes a table name and a set of key-value pairs in an array. Splits the key value pairs, constructs an INSERT statement and performs the insert.</p>
<p>Base class return statement handle object, while DB specific subclass should return row id.</p> <h3>InsertQueryString $TABLE_NAME @KEY_VALUE_PAIRS</h3>
<p>Takes a table name and a set of key-value pairs in an array. Splits the key value pairs, constructs an INSERT statement and returns query string and set of bind values.</p>
<p>This method is more useful for subclassing in DB specific handles. &quot;Insert&quot; method is preferred for end users.</p> <h3>InsertFromSelect</h3>
<p>Takes table name, array reference with columns, select query and list of bind values. Inserts data select by the query into the table.</p>
<p>To make sure call is portable every column in result of the query should have unique name or should be aliased. See &quot;InsertFromSelect&quot; in DBIx::SearchBuilder::Handle::Oracle for details.</p> <h3>UpdateRecordValue</h3>
<p>Takes a hash with fields: Table, Column, Value PrimaryKeys, and IsSQLFunction. Table, and Column should be obvious, Value is where you set the new value you want the column to have. The primary_keys field should be the lvalue of <b>DBIx::SearchBuilder::Record::PrimaryKeys()</b>. Finally IsSQLFunction is set when the Value is a SQL function. For example, you might have ('Value'=&gt;'PASSWORD(string)'), by setting IsSQLFunction that string will be inserted into the query directly rather then as a binding.</p> <h3>UpdateTableValue TABLE COLUMN NEW_VALUE RECORD_ID IS_SQL</h3>
<p>Update column COLUMN of table TABLE where the record id = RECORD_ID. if IS_SQL is set, don\'t quote the NEW_VALUE</p> <h2>SimpleUpdateFromSelect</h2>
<p>Takes table name, hash reference with (column, value) pairs, select query and list of bind values.</p>
<p>Updates the table, but only records with IDs returned by the selected query, eg:</p>

<pre>    UPDATE $table SET %values WHERE id IN ( $query )
</pre>
<p>It's simple as values are static and search only allowed by id.</p> <h2>DeleteFromSelect</h2>
<p>Takes table name, select query and list of bind values.</p>
<p>Deletes from the table, but only records with IDs returned by the select query, eg:</p>

<pre>    DELETE FROM $table WHERE id IN ($query)
</pre> <h3>SimpleQuery QUERY_STRING, [ BIND_VALUE, ... ]</h3>
<p>Execute the SQL string specified in QUERY_STRING</p> <h3>FetchResult QUERY, [ BIND_VALUE, ... ]</h3>
<p>Takes a SELECT query as a string, along with an array of BIND_VALUEs If the select succeeds, returns the first row as an array. Otherwise, returns a Class::ResturnValue object with the failure loaded up.</p> <h3>BinarySafeBLOBs</h3>
<p>Returns 1 if the current database supports BLOBs with embedded nulls. Returns undef if the current database doesn't support BLOBs with embedded nulls</p> <h3>KnowsBLOBs</h3>
<p>Returns 1 if the current database supports inserts of BLOBs automatically. Returns undef if the current database must be informed of BLOBs for inserts.</p> <h3>BLOBParams FIELD_NAME FIELD_TYPE</h3>
<p>Returns a hash ref for the bind_param call to identify BLOB types used by the current database for a particular column type.</p> <h3>DatabaseVersion [Short =&gt; 1]</h3>
<p>Returns the database's version.</p>
<p>If argument &quot;Short&quot; is true returns short variant, in other case returns whatever database handle/driver returns. By default returns short version, e.g. '4.1.23' or '8.0-rc4'.</p>
<p>Returns empty string on error or if database couldn't return version.</p>
<p>The base implementation uses a &quot;SELECT VERSION()&quot;</p> <h3>CaseSensitive</h3>
<p>Returns 1 if the current database's searches are case sensitive by default Returns undef otherwise</p> <h3>QuoteTableNames</h3>
<p>Returns 1 if table names will be quoted in queries, otherwise 0</p> <h3>_MakeClauseCaseInsensitive FIELD OPERATOR VALUE</h3>
<p>Takes a field, operator and value. performs the magic necessary to make your database treat this clause as case insensitive.</p>
<p>Returns a FIELD OPERATOR VALUE triple.</p> <h3>Transactions</h3>
<p>DBIx::SearchBuilder::Handle emulates nested transactions, by keeping a transaction stack depth.</p>
<p><b>NOTE:</b> In nested transactions you shouldn't mix rollbacks and commits, because only last action really do commit/rollback. For example next code would produce desired results:</p>

<pre>  $handle-&gt;BeginTransaction;
    $handle-&gt;BeginTransaction;
    ...
    $handle-&gt;Rollback;
    $handle-&gt;BeginTransaction;
    ...
    $handle-&gt;Commit;
  $handle-&gt;Commit;
</pre>
<p>Only last action(Commit in example) finilize transaction in DB.</p>
<p><i>BeginTransaction</i></p>
<p>Tells DBIx::SearchBuilder to begin a new SQL transaction. This will temporarily suspend Autocommit mode.</p>
<p><i>EndTransaction [Action =&gt; 'commit'] [Force =&gt; 0]</i></p>
<p>Tells to end the current transaction. Takes &quot;Action&quot; argument that could be &quot;commit&quot; or &quot;rollback&quot;, the default value is &quot;commit&quot;.</p>
<p>If &quot;Force&quot; argument is true then all nested transactions would be committed or rolled back.</p>
<p>If there is no transaction in progress then method throw warning unless action is forced.</p>
<p>Method returns true on success or false if an error occurred.</p>
<p><i>Commit [FORCE]</i></p>
<p>Tells to commit the current SQL transaction.</p>
<p>Method uses &quot;EndTransaction&quot; method, read its description.</p>
<p><i>Rollback [FORCE]</i></p>
<p>Tells to abort the current SQL transaction.</p>
<p>Method uses &quot;EndTransaction&quot; method, read its description.</p>
<p><i>ForceRollback</i></p>
<p>Force the handle to rollback. Whether or not we're deep in nested transactions.</p>
<p><i>TransactionDepth</i></p>
<p>Returns the current depth of the nested transaction stack. Returns &quot;undef&quot; if there is no connection to database.</p> <h3>ApplyLimits STATEMENTREF ROWS_PER_PAGE FIRST_ROW</h3>
<p>takes an SQL SELECT statement and massages it to return ROWS_PER_PAGE starting with FIRST_ROW;</p> <h3>Join { Paramhash }</h3>
<p>Takes a paramhash of everything Searchbuildler::Record does plus a parameter called 'SearchBuilder' that contains a ref to a SearchBuilder object'.</p>
<p>This performs the join.</p> <h3>MayBeNull</h3>
<p>Takes a &quot;SearchBuilder&quot; and &quot;ALIAS&quot; in a hash and resturns true if restrictions of the query allow NULLs in a table joined with the ALIAS, otherwise returns false value which means that you can use normal join instead of left for the aliased table.</p>
<p>Works only for queries have been built with &quot;Join&quot; in DBIx::SearchBuilder and &quot;Limit&quot; in DBIx::SearchBuilder methods, for other cases return true value to avoid fault optimizations.</p> <h3>DistinctQuery STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</p> <h3>DistinctQueryAndCount STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set and the total count of potential records.</p> <h3>DistinctCount STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</p> <h3>Log MESSAGE</h3>
<p>Takes a single argument, a message to log.</p>
<p>Currently prints that message to STDERR</p> <h3>SimpleDateTimeFunctions</h3>
<p>See &quot;DateTimeFunction&quot; for details on supported functions. This method is for implementers of custom DB connectors.</p>
<p>Returns hash reference with (function name, sql template) pairs.</p> <h3>DateTimeFunction</h3>
<p>Takes named arguments:</p>
<ul> <li>Field - SQL expression date/time function should be applied to. Note that this argument is used as is without any kind of quoting.</li> <li>Type - name of the function, see supported values below.</li> <li>Timezone - optional hash reference with From and To values, see &quot;ConvertTimezoneFunction&quot; for details.</li>
</ul>
<p>Returns SQL statement. Returns NULL if function is not supported.</p>
<p><i>Supported functions</i></p>
<p>Type value in &quot;DateTimeFunction&quot; is case insesitive. Spaces, underscores and dashes are ignored. So 'date time', 'DateTime' and 'date_time' are all synonyms. The following functions are supported:</p>
<ul> <li>date time - as is, no conversion, except applying timezone conversion if it's provided.</li> <li>time - time only</li> <li>hourly - datetime prefix up to the hours, e.g. '2010-03-25 16'</li> <li>hour - hour, 0 - 23</li> <li>date - date only</li> <li>daily - synonym for date</li> <li>day of week - 0 - 6, 0 - Sunday</li> <li>day - day of month, 1 - 31</li> <li>day of month - synonym for day</li> <li>day of year - 1 - 366, support is database dependent</li> <li>month - 1 - 12</li> <li>monthly - year and month prefix, e.g. '2010-11'</li> <li>year - e.g. '2023'</li> <li>annually - synonym for year</li> <li>week of year - 0-53, presence of zero week, 1st week meaning and whether week starts on Monday or Sunday heavily depends on database.</li>
</ul> <h3>ConvertTimezoneFunction</h3>
<p>Generates a function applied to Field argument that converts timezone. By default converts from UTC. Examples:</p>

<pre>    # UTC =&gt; Moscow
    $handle-&gt;ConvertTimezoneFunction( Field =&gt; '?', To =&gt; 'Europe/Moscow');
</pre>
<p>If there is problem with arguments or timezones are equal then Field returned without any function applied. Field argument is not escaped in any way, it's your job.</p>
<p>Implementation is very database specific. To be portable convert from UTC or to UTC. Some databases have internal storage for information about timezones that should be kept up to date. Read documentation for your DB.</p> <h3>DateTimeIntervalFunction</h3>
<p>Generates a function to calculate interval in seconds between two dates. Takes From and To arguments which can be either scalar or a hash. Hash is processed with &quot;CombineFunctionWithField&quot; in DBIx::SearchBuilder.</p>
<p>Arguments are not quoted or escaped in any way. It's caller's job.</p> <h3>NullsOrder</h3>
<p>Sets order of NULLs when sorting columns when called with mode, but only if DB supports it. Modes:</p>
<ul> <li>small <p>NULLs are smaller then anything else, so come first when order is ASC and last otherwise.</p> </li> <li>large <p>NULLs are larger then anything else.</p> </li> <li>first <p>NULLs are always first.</p> </li> <li>last <p>NULLs are always last.</p> </li> <li>default <p>Return back to DB's default behaviour.</p> </li>
</ul>
<p>When called without argument returns metadata required to generate SQL.</p> <h3>HasSupportForNullsOrder</h3>
<p>Returns true value if DB supports adjusting NULLs order while sorting a column, for example &quot;ORDER BY Value ASC NULLS FIRST&quot;.</p> <h3>HasSupportForCombineSearchAndCount</h3>
<p>Returns true value if DB supports to combine search and count in single query.</p> <h3>HasSupportForEmptyString</h3>
<p>Returns true value if DB supports empty string.</p> <h3>QuoteName</h3>
<p>Quote table or column name to avoid reserved word errors.</p>
<p>Returns same value passed unless over-ridden in database-specific subclass.</p> <h3>DequoteName</h3>
<p>Undo the effects of QuoteName by removing quoting.</p> <h3>$MAX_BIND_PARAMS</h3>
<p>Maximum number of bind parameters allowed when converting a query from literal values to placeholders. Defaults to 65,535 (the MySQL limit). If a query would require more placeholders than this value, the query is left as-is with literal values and no bind parameters are extracted.</p>
<p>You can override this in driver subclasses or in tests to accommodate databases with different limits:</p>

<pre>    local $DBIx::SearchBuilder::Handle::MAX_BIND_PARAMS = 32_767;
</pre> <h3>DESTROY</h3>
<p>When we get rid of the Searchbuilder::Handle, we need to disconnect from the database</p> <h3>CastAsDecimal FIELD</h3>
<p>Cast the given field as decimal.</p>
<p>E.g. on Pg, it's &quot;CAST(Content AS DECIMAL)&quot;.</p>
