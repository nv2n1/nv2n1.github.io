---
title: "DBD::Firebird(3)"
name: "dbd-firebird"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-firebird/"
description: "DBD::Firebird – DBI driver for Firebird RDBMS server"
---

<p>DBD::Firebird – DBI driver for Firebird RDBMS server</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBI;
  $dbh = DBI-&gt;connect("dbi:Firebird:db=$dbname", $user, $password);
  # See the DBI module documentation for full details</code></pre><h2>DESCRIPTION</h2>
<p>DBD::Firebird is a Perl module which works with the DBI module to provide access to Firebird databases.</p> <h2>MODULE DOCUMENTATION</h2>
<p>This documentation describes driver specific behavior and restrictions. It is not supposed to be used as the only reference for the user. In any case consult the DBI documentation first !</p> <h2>THE DBI CLASS</h2> <h3>DBI Class Methods</h3>
<dl> 
<dt><b>connect</b></dt> 
<dd>To connect to a database with a minimum of parameters, use the following syntax:  <pre>  $dbh = DBI-&gt;connect(&quot;dbi:Firebird:dbname=$dbname&quot;, $user, $password);
    </pre> <p>If omitted, $user defaults to the ISC_USER environment variable (or, failing that, the DBI-standard DBI_USER environment variable). Similarly, $password defaults to ISC_PASSWORD (or DBI_PASS). If $dbname is blank, that is, <i>&quot;dbi:Firebird:dbname=&quot;</i>, the environment variable ISC_DATABASE is substituted.</p> <p>The DSN may take several optional parameters, which may be split over multiple lines. Here is an example of connect statement which uses all possible parameters:</p>  <pre>   $dsn =&lt;&lt; &quot;DSN&quot;;
 dbi:Firebird:dbname=$dbname;
 host=$host;
 port=$port;
 ib_dialect=$dialect;
 ib_role=$role;
 ib_charset=$charset;
 ib_cache=$cache;
 ib_db_triggers=0;
 timeout=$timeout
 DSN
 $dbh =  DBI-&gt;connect($dsn, $username, $password);
    </pre> <p>The $dsn is prefixed by 'dbi:Firebird:', and consists of key-value parameters separated by <b>semicolons</b>. New line may be added after the semicolon. The following is the list of valid parameters and their respective meanings:</p>  <pre>    parameter       meaning                                 optional?
    -----------------------------------------------------------------
    database        path to the database                    required
    dbname          path to the database
    db              path to the database
    hostname        hostname / IP address                   optional
    host            hostname / IP address
    port            port number                             optional
    timeout         connect timeout in seconds              optional
    ib_dialect      the SQL dialect to be used              optional
    ib_role         the role of the user                    optional
    ib_charset      character set to be used                optional
    ib_cache        number of database cache buffers        optional
    ib_dbkey_scope  change default duration of RDB$DB_KEY   optional
    ib_db_triggers  enable/disable database-level triggers  optional
                    defaults to 1 (enabled)
    </pre> <p><b>database</b> could be used interchangebly with <b>dbname</b> and <b>db</b>. To connect to a remote host, use the <b>host</b> parameter. Here is an example of DSN to connect to a remote Windows host:</p>  <pre> $dsn = &quot;dbi:Firebird:db=C:/temp/test.gdb;host=example.com;ib_dialect=3&quot;;
    </pre> <p>Database file alias can be used too in connection string. In the following example, &quot;billing&quot; is defined in aliases.conf:</p>  <pre> $dsn = 'dbi:Firebird:hostname=192.168.88.5;db=billing;ib_dialect=3';
    </pre> <p>Firebird as of version 1.0 listens on port specified within the services file. To connect to port other than the default 3050, add the port number at the end of host name, separated by a slash. Example:</p>  <pre> $dsn = 'dbi:Firebird:db=/data/test.gdb;host=localhost/3060';
    </pre> <p>Firebird 1.0 introduces <b>SQL dialect</b> to provide backward compatibility with databases created by older versions of Firebird (pre 1.0). In short, SQL dialect controls how Firebird interprets:</p>  <pre> - double quotes
 - the DATE datatype
 - decimal and numeric datatypes
 - new 1.0 reserved keywords
    </pre> <p>Valid values for <b>ib_dialect</b> are 1 and 3 .The driver's default value is 3 (Currently it is possible to create databases in Dialect 1 and 3 only, however it is recommended that you use Dialect 3 exclusively, since Dialect 1 will eventually be deprecated. Dialect 2 cannot be used to create a database since it only serves to convert Dialect 1 to Dialect 3).</p> <p>http://www.firebirdsql.org/file/documentation/reference_manuals/user_manuals/html/isql-dialects.html</p> <p><b>ib_role</b> specifies the role of the connecting user. <b>SQL role</b> is implemented by Firebird to make database administration easier when dealing with lots of users. A detailed reading can be found at:</p>  <pre> http://www.ibphoenix.com/resources/documents/general/doc_59
    </pre> <p>If <b>ib_cache</b> is not specified, the default database's cache size value will be used. The Firebird Operation Guide discusses in full length the importance of this parameter to gain the best performance.</p> </dd> 
<dt><b>available_drivers</b></dt> 
<dd> <pre>  @driver_names = DBI-&gt;available_drivers;
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd> 
<dt><b>data_sources</b></dt> 
<dd>This method is not yet implemented.</dd> 
<dt><b>trace</b></dt> 
<dd> <pre>  DBI-&gt;trace($trace_level, $trace_file)
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd>
</dl> <h3>DBI Dynamic Attributes</h3>
<p>See Common Methods.</p> <h2>METHODS COMMON TO ALL DBI HANDLES</h2>
<dl> 
<dt><b>err</b></dt> 
<dd> <pre>  $rv = $h-&gt;err;
    </pre> <p>Supported by the driver as proposed by DBI.</p> </dd> 
<dt><b>errstr</b></dt> 
<dd> <pre>  $str = $h-&gt;errstr;
    </pre> <p>Supported by the driver as proposed by DBI.</p> </dd> 
<dt><b>state</b></dt> 
<dd>This method is not yet implemented.</dd> 
<dt><b>trace</b></dt> 
<dd> <pre>  $h-&gt;trace($trace_level, $trace_filename);
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd> 
<dt><b>trace_msg</b></dt> 
<dd> <pre>  $h-&gt;trace_msg($message_text);
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd> 
<dt><b>func</b></dt> 
<dd>See <b>Transactions</b> section for information about invoking ib_set_tx_param() from <b>func()</b> method.</dd>
</dl> <h2>ATTRIBUTES COMMON TO ALL DBI HANDLES</h2>
<dl> 
<dt><b>Warn</b> (boolean, inherited)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>Active</b> (boolean, read-only)</dt> 
<dd>Supported by the driver as proposed by DBI. A database handle is active while it is connected and statement handle is active until it is finished.</dd> 
<dt><b>Kids</b> (integer, read-only)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>ActiveKids</b> (integer, read-only)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>CachedKids</b> (hash ref)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>CompatMode</b> (boolean, inherited)</dt> 
<dd>Not used by this driver.</dd> 
<dt><b>InactiveDestroy</b> (boolean)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>PrintError</b> (boolean, inherited)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>RaiseError</b> (boolean, inherited)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>ChopBlanks</b> (boolean, inherited)</dt> 
<dd>Supported by the driver as proposed by DBI.</dd> 
<dt><b>LongReadLen</b> (integer, inherited)</dt> 
<dd>Supported by the driver as proposed by DBI.The default value is 80 bytes.</dd> 
<dt><b>LongTruncOk</b> (boolean, inherited)</dt> 
<dd>Supported by the driver as proposed by DBI.</dd> 
<dt><b>Taint</b> (boolean, inherited)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd>
</dl> <h2>DATABASE HANDLE OBJECTS</h2> <h3>Database Handle Methods</h3>
<dl> 
<dt><b>selectrow_array</b></dt> 
<dd> <pre>  @row_ary = $dbh-&gt;selectrow_array($statement, \%attr, @bind_values);
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd> 
<dt><b>selectall_arrayref</b></dt> 
<dd> <pre>  $ary_ref = $dbh-&gt;selectall_arrayref($statement, \%attr, @bind_values);
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd> 
<dt><b>selectcol_arrayref</b></dt> 
<dd> <pre>  $ary_ref = $dbh-&gt;selectcol_arrayref($statement, \%attr, @bind_values);
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd> 
<dt><b>prepare</b></dt> 
<dd> <pre>  $sth = $dbh-&gt;prepare($statement, \%attr);
    </pre> <p>Supported by the driver as proposed by DBI. When AutoCommit is On, this method implicitly starts a new transaction, which will be automatically committed after the following <b>execute()</b> or the last <b>fetch()</b>, depending on the statement type. For select statements, commit automatically takes place after the last <b>fetch()</b>, or by explicitly calling <b>finish()</b> method if there are any rows remaining. For non-select statements, <b>execute()</b> will implicitly commits the transaction.</p> </dd> 
<dt><b>prepare_cached</b></dt> 
<dd> <pre>  $sth = $dbh-&gt;prepare_cached($statement, \%attr);
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd> 
<dt><b>do</b></dt> 
<dd> <pre>  $rv  = $dbh-&gt;do($statement, \%attr, @bind_values);
    </pre> <p>Supported by the driver as proposed by DBI. This should be used for non-select statements, where the driver doesn't take the conservative prepare - execute steps, thereby speeding up the execution time. But if this method is used with bind values, the speed advantage diminishes as this method calls <b>prepare()</b> for binding the placeholders. Instead of calling this method repeatedly with bind values, it would be better to call <b>prepare()</b> once, and <b>execute()</b> many times.</p> <p>See the notes for the execute method elsewhere in this document. Unlike the execute method, currently this method doesn't return the number of affected rows.</p> </dd> 
<dt><b>commit</b></dt> 
<dd> <pre>  $rc  = $dbh-&gt;commit;
    </pre> <p>Supported by the driver as proposed by DBI. See also the notes about <b>Transactions</b> elsewhere in this document.</p> </dd> 
<dt><b>rollback</b></dt> 
<dd> <pre>  $rc  = $dbh-&gt;rollback;
    </pre> <p>Supported by the driver as proposed by DBI. See also the notes about <b>Transactions</b> elsewhere in this document.</p> </dd> 
<dt><b>disconnect</b></dt> 
<dd> <pre>  $rc  = $dbh-&gt;disconnect;
    </pre> <p>Supported by the driver as proposed by DBI.</p> </dd> 
<dt><b>ping</b></dt> 
<dd> <pre>  $rc = $dbh-&gt;ping;
    </pre> <p>This driver supports the ping-method, which can be used to check the validity of a database-handle. This is especially required by &quot;Apache::DBI&quot;.</p> </dd> 
<dt><b>primary_key_info</b></dt> 
<dd> <pre>  $sth = $dbh-&gt;primary_key_info('', '', $table_name);
  @pks = $dbh-&gt;primary_key('', '', $table_name);
    </pre> <p>Supported by the driver as proposed by DBI. Note that catalog and schema are ignored.</p> </dd> 
<dt><b>table_info</b></dt> 
<dd> <pre>  $sth = $dbh-&gt;table_info;
    </pre> <p>All Firebird versions support the basic DBI-specified columns (TABLE_NAME, TABLE_TYPE, etc.) as well as &quot;IB_TABLE_OWNER&quot;. Peculiar versions may return additional fields, prefixed by &quot;IB_&quot;.</p> <p>Table searching may not work as expected on older Interbase/Firebird engines which do not natively offer a <b>TRIM()</b> function. Some engines store TABLE_NAME in a blank-padded CHAR field, and a search for table name is performed via a SQL &quot;LIKE&quot; predicate, which is sensitive to blanks. That is:</p>  <pre>  $dbh-&gt;table_info('', '', 'FOO');  # May not find table &quot;FOO&quot;, depending on
                                    # FB version
  $dbh-&gt;table_info('', '', 'FOO%'); # Will always find &quot;FOO&quot;, but also tables
                                    # &quot;FOOD&quot;, &quot;FOOT&quot;, etc.
    </pre> <p>Future versions of DBD::Firebird may attempt to work around this irritating limitation, at the expense of efficiency.</p> <p>Note that Firebird implementations do not presently support the DBI concepts of 'catalog' and 'schema', so these parameters are effectively ignored.</p> </dd> 
<dt><b>tables</b></dt> 
<dd> <pre>  @names = $dbh-&gt;tables;
    </pre> <p>Returns a list of tables, excluding any 'SYSTEM TABLE' types.</p> </dd> 
<dt><b>type_info_all</b></dt> 
<dd> <pre>  $type_info_all = $dbh-&gt;type_info_all;
    </pre> <p>Supported by the driver as proposed by DBI.</p> <p>For further details concerning the Firebird specific data-types please read the Firebird Data Definition Guide</p> <p>http://www.firebirdsql.org/en/reference-manuals/</p> </dd> 
<dt><b>type_info</b></dt> 
<dd> <pre>  @type_info = $dbh-&gt;type_info($data_type);
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd> 
<dt><b>quote</b></dt> 
<dd> <pre>  $sql = $dbh-&gt;quote($value, $data_type);
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd>
</dl> <h3>Database Handle Attributes</h3>
<dl> 
<dt><b>AutoCommit</b> (boolean)</dt> 
<dd>Supported by the driver as proposed by DBI. According to the classification of DBI, Firebird is a database, in which a transaction must be explicitly started. Without starting a transaction, every change to the database becomes immediately permanent. The default of AutoCommit is on, which corresponds to the DBI's default. When setting AutoCommit to off, a transaction will be started and every commit or rollback will automatically start a new transaction. For details see the notes about <b>Transactions</b> elsewhere in this document.</dd> 
<dt><b>Driver</b> (handle)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>Name</b> (string, read-only)</dt> 
<dd>Not yet implemented.</dd> 
<dt><b>RowCacheSize</b> (integer)</dt> 
<dd>Implemented by DBI, not used by the driver.</dd> 
<dt><b>ib_softcommit</b> (driver-specific, boolean)</dt> 
<dd>Set this attribute to TRUE to use Firebird's soft commit feature (default to FALSE). Soft commit retains the internal transaction handle when committing a transaction, while the default commit behavior always closes and invalidates the transaction handle. <p>Since the transaction handle is still open, there is no need to start a new transaction upon every commit, so applications can gain performance improvement. Using soft commit is also desirable when dealing with nested statement handles under AutoCommit on.</p> <p>Switching the attribute's value from TRUE to FALSE will force hard commit thus closing the current transaction.</p> </dd> 
<dt><b>ib_enable_utf8</b> (driver-specific, boolean)</dt> 
<dd>Setting this attribute to TRUE will cause any Perl Unicode strings supplied as statement parameters to be downgraded to octet sequences before passing them to Firebird. <p>Also, any character data retrieved from the database (CHAR, VARCHAR, BLOB sub_type TEXT) will be upgraded to Perl Unicode strings.</p> <p><b>Caveat</b>: Currently this is supported only if the <b>ib_charset</b> DSN parameter is &quot;UTF8&quot;. In the future, encoding and decoding to/from arbitrary character set may be implemented.</p> <p>Example:</p>  <pre>    $dbh = DBI-&gt;connect( 'dbi:Firebird:db=database.fdb;ib_charset=UTF8',
        { ib_enable_utf8 =&gt; 1 } );
    </pre> </dd>
</dl> <h2>STATEMENT HANDLE OBJECTS</h2> <h3>Statement Handle Methods</h3>
<dl> 
<dt><b>bind_param</b></dt> 
<dd>Supported by the driver as proposed by DBI. The SQL data type passed as the third argument is ignored.</dd> 
<dt><b>bind_param_array</b></dt> 
<dd>Supported by the driver as proposed by DBI. The attributes, supplied in the optional third parameter are ignored.</dd> 
<dt><b>bind_param_inout</b></dt> 
<dd>Not supported by this driver.</dd> 
<dt><b>execute</b></dt> 
<dd> <pre>  $rv = $sth-&gt;execute(@bind_values);
    </pre> <p>Supported by the driver as proposed by DBI.</p> </dd> 
<dt><b>fetchrow_arrayref</b></dt> 
<dd> <pre>  $ary_ref = $sth-&gt;fetchrow_arrayref;
    </pre> <p>Supported by the driver as proposed by DBI.</p> </dd> 
<dt><b>fetchrow_array</b></dt> 
<dd> <pre>  @ary = $sth-&gt;fetchrow_array;
    </pre> <p>Supported by the driver as proposed by DBI.</p> </dd> 
<dt><b>fetchrow_hashref</b></dt> 
<dd> <pre>  $hash_ref = $sth-&gt;fetchrow_hashref;
    </pre> <p>Supported by the driver as proposed by DBI.</p> </dd> 
<dt><b>fetchall_arrayref</b></dt> 
<dd> <pre>  $tbl_ary_ref = $sth-&gt;fetchall_arrayref;
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd> 
<dt><b>finish</b></dt> 
<dd> <pre>  $rc = $sth-&gt;finish;
    </pre> <p>Supported by the driver as proposed by DBI.</p> </dd> 
<dt><b>rows</b></dt> 
<dd> <pre>  $rv = $sth-&gt;rows;
    </pre> <p>Supported by the driver as proposed by DBI. It returns the number of <b>fetched</b> rows for select statements, otherwise it returns -1 (unknown number of affected rows).</p> </dd> 
<dt><b>bind_col</b></dt> 
<dd> <pre>  $rc = $sth-&gt;bind_col($column_number, \$var_to_bind, \%attr);
    </pre> <p>Supported by the driver as proposed by DBI.</p> </dd> 
<dt><b>bind_columns</b></dt> 
<dd> <pre>  $rc = $sth-&gt;bind_columns(\%attr, @list_of_refs_to_vars_to_bind);
    </pre> <p>Supported by the driver as proposed by DBI.</p> </dd> 
<dt><b>dump_results</b></dt> 
<dd> <pre>  $rows = $sth-&gt;dump_results($maxlen, $lsep, $fsep, $fh);
    </pre> <p>Implemented by DBI, no driver-specific impact.</p> </dd>
</dl> <h3>Statement Handle Attributes</h3>
<dl> 
<dt><b>NUM_OF_FIELDS</b> (integer, read-only)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>NUM_OF_PARAMS</b> (integer, read-only)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>NAME</b> (array-ref, read-only)</dt> 
<dd>Supported by the driver as proposed by DBI.</dd> 
<dt><b>NAME_lc</b> (array-ref, read-only)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>NAME_uc</b> (array-ref, read-only)</dt> 
<dd>Implemented by DBI, no driver-specific impact.</dd> 
<dt><b>TYPE</b> (array-ref, read-only)</dt> 
<dd>Supported by the driver as proposed by DBI, with the restriction, that the types are Firebird specific data-types which do not correspond to international standards.</dd> 
<dt><b>PRECISION</b> (array-ref, read-only)</dt> 
<dd>Supported by the driver as proposed by DBI.</dd> 
<dt><b>SCALE</b> (array-ref, read-only)</dt> 
<dd>Supported by the driver as proposed by DBI.</dd> 
<dt><b>NULLABLE</b> (array-ref, read-only)</dt> 
<dd>Supported by the driver as proposed by DBI.</dd> 
<dt><b>CursorName</b> (string, read-only)</dt> 
<dd>Supported by the driver as proposed by DBI.</dd> 
<dt><b>Statement</b> (string, read-only)</dt> 
<dd>Supported by the driver as proposed by DBI.</dd> 
<dt><b>RowCache</b> (integer, read-only)</dt> 
<dd>Not supported by the driver.</dd> 
<dt><b>ParamValues</b> (hashref, read-only)</dt> 
<dd>Supported by the driver as proposed by DBI.</dd>
</dl> <h2>TRANSACTION SUPPORT</h2>
<p>The transaction behavior is controlled with the attribute AutoCommit. For a complete definition of AutoCommit please refer to the DBI documentation.</p>
<p>According to the DBI specification the default for AutoCommit is TRUE. In this mode, any change to the database becomes valid immediately. Any <b>commit()</b> or <b>rollback()</b> will be rejected.</p>
<p>If AutoCommit is switched-off, immediately a transaction will be started. A <b>rollback()</b> will rollback and close the active transaction, then implicitly start a new transaction. A disconnect will issue a rollback.</p>
<p>Firebird provides fine control over transaction behavior, where users can specify the access mode, the isolation level, the lock resolution, and the table reservation (for a specified table). For this purpose, ib_set_tx_param() database handle method is available.</p>
<p>Upon a successful connect(), these default parameter values will be used for every SQL operation:</p>

<pre>    Access mode:        read_write
    Isolation level:    snapshot
    Lock resolution:    wait
</pre>
<p>Any of the above value can be changed using ib_set_tx_param().</p>
<dl> 
<dt><b>ib_set_tx_param</b></dt> 
<dd> <pre> $dbh-&gt;func( 
    -access_mode     =&gt; 'read_write',
    -isolation_level =&gt; 'read_committed',
    -lock_resolution =&gt; 'wait',
    'ib_set_tx_param'
 );
    </pre> <p>Valid value for &quot;-access_mode&quot; is &quot;read_write&quot;, or &quot;read_only&quot;.</p> <p>Valid value for &quot;-lock_resolution&quot; is &quot;wait&quot;, or &quot;no_wait&quot;. In Firebird 2.0, a timeout value for wait is introduced. This can be specified using hash ref as lock_resolution value:</p>  <pre> $dbh-&gt;func(
    -lock_resolution =&gt; { wait =&gt; 5 }, # wait for 5 seconds
    'ib_set_tx_param'
 );
    </pre> <p>&quot;-isolation_level&quot; may be: &quot;read_committed&quot;, &quot;snapshot&quot;, &quot;snapshot_table_stability&quot;.</p> <p>If &quot;read_committed&quot; is to be used with &quot;record_version&quot; or &quot;no_record_version&quot;, then they should be inside an anonymous array:</p>  <pre> $dbh-&gt;func( 
    -isolation_level =&gt; ['read_committed', 'record_version'],
    'ib_set_tx_param'
 );
    </pre> <p>Table reservation is supported since &quot;DBD::Firebird 0.30&quot;. Names of the tables to reserve as well as their reservation params/values are specified inside a hashref, which is then passed as the value of &quot;-reserving&quot;.</p> <p>The following example reserves &quot;foo_table&quot; with &quot;read&quot; lock and &quot;bar_table&quot; with &quot;read&quot; lock and &quot;protected&quot; access:</p>  <pre> $dbh-&gt;func(
    -access_mode     =&gt; 'read_write',
    -isolation_level =&gt; 'read_committed',
    -lock_resolution =&gt; 'wait',
    -reserving       =&gt;
        {
            foo_table =&gt; {
                lock    =&gt; 'read',
            },
            bar_table =&gt; {
                lock    =&gt; 'read',
                access  =&gt; 'protected',
            },
        },
    'ib_set_tx_param'
 );
    </pre> <p>Possible table reservation parameters are:</p> </dd>
</dl> <dl> 
<dt>&quot;access&quot; (optional)</dt> 
<dd>Valid values are &quot;shared&quot; or &quot;protected&quot;.</dd> 
<dt>&quot;lock&quot; (required)</dt> 
<dd>Valid values are &quot;read&quot; or &quot;write&quot;.</dd>
</dl> <p>Under &quot;AutoCommit&quot; mode, invoking this method doesn't only change the transaction parameters (as with &quot;AutoCommit&quot; off), but also commits the current transaction. The new transaction parameters will be used in any newly started transaction.</p>
<p>ib_set_tx_param() can also be invoked with no parameter in which it resets transaction parameters to the default value.</p> <h2>DATE, TIME, and TIMESTAMP FORMATTING SUPPORT</h2>
<p>&quot;DBD::Firebird&quot; supports various formats for query results of DATE, TIME, and TIMESTAMP types.</p>
<p>By default, it uses &quot;%c&quot; for TIMESTAMP, &quot;%x&quot; for DATE, and &quot;%X&quot; for TIME, and pass them to ANSI C's <b>strftime()</b> function to format your query results. These values are respectively stored in ib_timestampformat, ib_dateformat, and ib_timeformat attributes, and may be changed in two ways:</p>
<ul> <li>At $dbh level <p>This replaces the default values. Example:</p>  <pre> $dbh-&gt;{ib_timestampformat} = '%m-%d-%Y %H:%M';
 $dbh-&gt;{ib_dateformat} = '%m-%d-%Y';
 $dbh-&gt;{ib_timeformat} = '%H:%M';
    </pre> </li> <li>At $sth level <p>This overrides the default values only for the currently prepared statement. Example:</p>  <pre> $attr = {
    ib_timestampformat =&gt; '%m-%d-%Y %H:%M',
    ib_dateformat =&gt; '%m-%d-%Y',
    ib_timeformat =&gt; '%H:%M',
 };
 # then, pass it to prepare() method. 
 $sth = $dbh-&gt;prepare($sql, $attr);
    </pre> </li>
</ul>
<p>Since locale settings affect the result of <b>strftime()</b>, if your application is designed to be portable across different locales, you may consider using these two special formats: 'TM' and 'ISO'. &quot;TM&quot; returns a 9-element list, much like Perl's <b>localtime()</b>. The &quot;ISO&quot; format applies <b>sprintf()</b>'s pattern &quot;%04d-%02d-%02d %02d:%02d:%02d.%04d&quot; for TIMESTAMP, &quot;%04d-%02d-%02d&quot; for DATE, and &quot;%02d:%02d:%02d.%04d&quot; for TIME.</p>
<p>&quot;$dbh-&gt;{ib_time_all}&quot; can be used to specify all of the three formats at once. Example:</p>

<pre> $dbh-&gt;{ib_time_all} = 'TM';
</pre> <h2>EVENT ALERT SUPPORT</h2>
<p>Event alerter is used to notify client applications whenever something is happened on the database. For this to work, a trigger should be created, which then calls POST_EVENT to post the event notification to the interested client. A client could behave in two ways: wait for the event synchronously, or register a callback which will be invoked asynchronously each time a posted event received.</p>
<dl> 
<dt>&quot;ib_init_event&quot;</dt> 
<dd> <pre> $evh = $dbh-&gt;func(@event_names, 'ib_init_event');
    </pre> <p>Creates an event handle from a list of event names.</p> </dd> 
<dt>&quot;ib_wait_event&quot;</dt> 
<dd> <pre> $dbh-&gt;func($evh, 'ib_wait_event');
    </pre> <p>Wait synchronously for particular events registered via event handle $evh. Returns a hashref containing pair(s) of posted event's name and its corresponding count, or undef on failure.</p> </dd> 
<dt>&quot;ib_register_callback&quot;</dt> 
<dd> <pre> my $cb = sub { my $posted_events = $_[0]; ++$::COUNT &lt; 6 };
 $dbh-&gt;func($evh, $cb, 'ib_register_callback');
 sub inc_count { my $posted_events = shift; ++$::COUNT &lt; 6 };
 $dbh-&gt;func($evh, \&amp;inc_count, 'ib_register_callback');
 # or anonyomus subroutine
 $dbh-&gt;func(
   $evh, 
   sub { my ($pe) = @_; ++$::COUNT &lt; 6 }, 
   'ib_register_callback'
 );
    </pre> <p>Associates an event handle with an asynchronous callback. A callback will be passed a hashref as its argument, this hashref contains pair(s) of posted event's name and its corresponding count.</p> <p>It is safe to call &quot;ib_register_callback&quot; multiple times for the same event handle. In this case, the previously registered callback will be automatically cancelled.</p> <p>If the callback returns FALSE, the registered callback will be no longer invoked, but internally it is still there until the event handle goes out of scope (or undef-ed), or you call &quot;ib_cancel_callback&quot; to actually disassociate it from the event handle.</p> </dd> 
<dt>&quot;ib_cancel_callback&quot;</dt> 
<dd> <pre> $dbh-&gt;func($evh, 'ib_cancel_callback');
    </pre> <p>Unregister a callback from an event handle. This function has a limitation, however, that it can't be called from inside a callback. In many cases, you won't need this function, since when an event handle goes out of scope, its associated callback(s) will be automatically cancelled before it is cleaned up.</p> </dd>
</dl> <h2>RETRIEVING FIREBIRD / INTERBASE SPECIFIC INFORMATION</h2>
<dl> 
<dt>&quot;ib_tx_info&quot;</dt> 
<dd> <pre> $hash_ref = $dbh-&gt;func('ib_tx_info');
    </pre> <p>Retrieve information about current active transaction.</p> </dd> 
<dt>&quot;ib_database_info&quot;</dt> 
<dd> <pre> $hash_ref = $dbh-&gt;func(@info, 'ib_database_info');
 $hash_ref = $dbh-&gt;func([@info], 'ib_database_info');
    </pre> <p>Retrieve database information from current connection.</p> </dd> 
<dt>&quot;ib_plan&quot;</dt> 
<dd> <pre> $plan = $sth-&gt;func('ib_plan');
    </pre> <p>Retrieve query plan from a prepared SQL statement.</p>  <pre> my $sth = $dbh-&gt;prepare('SELECT * FROM foo');
 print $sth-&gt;func('ib_plan'); # PLAN (FOO NATURAL)
    </pre> </dd> 
<dt>&quot;ib_drop_database&quot;</dt> 
<dd> <pre> $result = $dbh-&gt;func('ib_drop_database');
    </pre> <p>Drops the database, associated with the connection. The database handle is no longer valid after calling this function.</p> <p>Caution is advised as the drop is irrevocable.</p> </dd>
</dl> <h2>UNSUPPORTED SQL STATEMENTS</h2>
<p>Here is a list of SQL statements which can't be used. But this shouldn't be a problem, because their functionality are already provided by the DBI methods.</p>
<ul> <li>SET TRANSACTION <p>Use &quot;$dbh-&quot;func(..., 'set_tx_param')&gt; instead.</p> </li> <li>DESCRIBE <p>Provides information about columns that are retrieved by a DSQL statement, or about placeholders in a statement. This functionality is supported by the driver, and transparent for users. Column names are available via $sth-&gt;{NAME} attributes.</p> </li> <li>EXECUTE IMMEDIATE <p>Calling <b>do()</b> method without bind value(s) will do the same.</p> </li> <li>CLOSE, OPEN, DECLARE CURSOR <p>$sth-&gt;{CursorName} is automagically available upon executing a &quot;SELECT .. FOR UPDATE&quot; statement. A cursor is closed after the last <b>fetch()</b>, or by calling $sth-&gt;<b>finish()</b>.</p> </li> <li>PREPARE, EXECUTE, FETCH <p>Similar functionalities are obtained by using <b>prepare()</b>, <b>execute()</b>, and <b>fetch()</b> methods.</p> </li>
</ul> <h2>COMPATIBILITY WITH DBIx::* MODULES</h2>
<p>&quot;DBD::Firebird&quot; is known to work with &quot;DBIx::Recordset&quot; 0.21, and &quot;Apache::DBI&quot; 0.87. Yuri Vasiliev &lt;<i>yuri.vasiliev@targuscom.com</i>&gt; reported successful usage with Apache::AuthDBI (part of &quot;Apache::DBI&quot; 0.87 distribution).</p>
<p>The driver is untested with &quot;Apache::Session::DBI&quot;. Doesn't work with &quot;Tie::DBI&quot;. &quot;Tie::DBI&quot; calls $dbh-&gt;prepare(&quot;LISTFIELDS $table_name&quot;) on which Firebird fails to parse. I think that the call should be made within an eval block.</p> <h2>SERVICE METHODS</h2> <h3>DBD::Firebird-&gt;create_database( { params... } )</h3>
<p>A class method for creating empty databases.</p>
<p>The method croaks on error. Params may be:</p>
<dl> 
<dt>db_path (string, required)</dt> 
<dd>Path to database, including host name if necessary. <p>Examples:</p> </dd>
</dl> <dl> 
<dt>server:/path/to/db.fdb</dt> 
 
<dt>/srv/db/base.fdb</dt> 

</dl> 
<dl> 
<dt>user (string, optional)</dt> 
<dd>User name to be used for the request.</dd> 
<dt>password (string, optional)</dt> 
<dd>Password to be used for the request.</dd> 
<dt>page_size (integer, optional)</dt> 
<dd>Page size of the newly created database. Should be something supported by the server. Firebird 2.5 supports the following page sizes: 1024, 2048, 4096, 8192 and 16384 and defaults to 4096.</dd> 
<dt>character_set (string, optional)</dt> 
<dd>The default character set of the database. Firebird 2.5 defaults to &quot;NONE&quot;.</dd> 
<dt>dialect (integer, optional)</dt> 
<dd>The dialect of the database. Defaults to 3.</dd>
</dl>
<p>After creation, the new database can be used after connecting to it with the usual DBI-&gt;connect(...)</p> <h3>DBD::Firebird-&gt;gfix( { params } )</h3>
<p>A class method for simulating a subset of the functionality of the Firebird's <b><a href="/docs/linux/man/1-gfix/">gfix</a></b>(1) utility.</p>
<p>Params is a hash reference, with the following keys:</p>
<dl> 
<dt>db_path (string, required)</dt> 
<dd>The path to the database to connect to. Should include host name if necessary.</dd> 
<dt>user (string, optional)</dt> 
<dd>User name to connect as. Must be SYSDBA or database owner.</dd> 
<dt>password (string, optional)</dt> 
<dd>Password to be used for the connection. <p>Note that user and password are not needed for embedded connections.</p> </dd> 
<dt>forced_writes (boolean, optional)</dt> 
<dd>If given, sets the forced writes flag of the database, causing Firebird to use synchronous writes when working with that database.</dd> 
<dt>buffers (integer, optional)</dt> 
<dd>If given, sets the default number of buffers for the database. Can be overridden on connect time. Note that buffers are measured in database pages, not bytes.</dd>
</dl> <h2>FAQ</h2> <h3>Why do some operations performing positioned update and delete fail when AutoCommit is on?</h3>
<p>For example, the following code snippet fails:</p>

<pre> $sth = $dbh-&gt;prepare(
 &quot;SELECT * FROM ORDERS WHERE user_id &lt; 5 FOR UPDATE OF comment&quot;);
 $sth-&gt;execute;
 while (@res = $sth-&gt;fetchrow_array) {
     $dbh-&gt;do(&quot;UPDATE ORDERS SET comment = 'Wonderful' WHERE 
     CURRENT OF $sth-&gt;{CursorName}&quot;);
 }
</pre>
<p>When <b>AutoCommit is on</b>, a transaction is started within <b>prepare()</b>, and committed automatically after the last <b>fetch()</b>, or within <b>finish()</b>. Within <b>do()</b>, a transaction is started right before the statement is executed, and gets committed right after the statement is executed. The transaction handle is stored within the database handle. The driver is smart enough not to override an active transaction handle with a new one. So, if you notice the snippet above, after the first <b>fetchrow_array()</b>, the <b>do()</b> is still using the same transaction context, but as soon as it has finished executing the statement, it <b>commits</b> the transaction, whereas the next <b>fetchrow_array()</b> still needs the transaction context!</p>
<p>So the secret to make this work is <b>to keep the transaction open</b>. This can be done in two ways:</p>
<ul> <li>Using AutoCommit = 0 <p>If yours is default to AutoCommit on, you can put the snippet within a block:</p>  <pre> {
     $dbh-&gt;{AutoCommit} = 0;
     # same actions like above ....
     $dbh-&gt;commit;
 }
    </pre> </li> <li>Using $dbh-&gt;{ib_softcommit} = 1 <p>This is a driver-specific attribute,You may want to look at t/70-nested-sth.t to see it in action.</p> </li>
</ul> <h3>Why do nested statement handles break under AutoCommit mode?</h3>
<p>The same explanation as above applies. The workaround is also much alike:</p>

<pre> {
     $dbh-&gt;{AutoCommit} = 0;
     $sth1 = $dbh-&gt;prepare(&quot;SELECT * FROM $table&quot;);
     $sth2 = $dbh-&gt;prepare(&quot;SELECT * FROM $table WHERE id = ?&quot;);
     $sth1-&gt;execute;
     while ($row = $sth1-&gt;fetchrow_arrayref) {
        $sth2-&gt;execute($row-&gt;[0]);
        $res = $sth2-&gt;fetchall_arrayref;
     }
     $dbh-&gt;commit;
 }
</pre>
<p>You may also use $dbh-&gt;{ib_softcommit} please check t/70nested-sth.t for an example on how to use it.</p> <h3>Why do placeholders fail to bind, generating unknown datatype error message?</h3>
<p>You can't bind a field name. The following example will fail:</p>

<pre> $sth = $dbh-&gt;prepare(&quot;SELECT (?) FROM $table&quot;);
 $sth-&gt;execute('user_id');
</pre>
<p>There are cases where placeholders can't be used in conjunction with COLLATE clause, such as this:</p>

<pre> SELECT * FROM $table WHERE UPPER(author) LIKE UPPER(? COLLATE FR_CA);
</pre>
<p>This deals with the Firebird's SQL parser, not with &quot;DBD::Firebird&quot;. The driver just passes SQL statements through the engine.</p> <h3>How to do automatic increment for a specific field?</h3>
<p>Create a sequence and a trigger to associate it with the field. The following example creates a sequence named PROD_ID_SEQ, and a trigger for table ORDERS which uses the generator to perform auto increment on field PRODUCE_ID with increment size of 1.</p>

<pre> $dbh-&gt;do(&quot;create sequence PROD_ID_SEQ&quot;);
 $dbh-&gt;do(
 &quot;CREATE TRIGGER INC_PROD_ID FOR ORDERS
 BEFORE INSERT POSITION 0
 AS BEGIN
   NEW.PRODUCE_ID = NEXT VALUE FOR PROD_ID_SEQ;
 END&quot;);
</pre>
<p>From Firebird 3.0 there is Identity support</p> <h3>How can I perform LIMIT clause as I usually do in MySQL?</h3>
<p>&quot;LIMIT&quot; clause let users to fetch only a portion rather than the whole records as the result of a query. This is particularly efficient and useful for paging feature on web pages, where users can navigate back and forth between pages.</p>
<p>Using Firebird 2.5.x this can be implemented by using &quot;ROWS&quot; .</p>

<pre> http://www.firebirdsql.org/refdocs/langrefupd21-select.html#langrefupd21-select-rows
</pre>
<p>For example, to display a portion of table employee within your application:</p>

<pre> # fetch record 1 - 5:
 $res = $dbh-&gt;selectall_arrayref(&quot;SELECT * FROM employee rows 1 to 5)&quot;);
 # fetch record 6 - 10: 
 $res = $dbh-&gt;selectall_arrayref(&quot;SELECT * FROM employee rows 6 to 10)&quot;);
</pre> <h3>How can I use the date/time formatting attributes?</h3>
<p>Those attributes take the same format as the C function <b>strftime()</b>'s. Examples:</p>

<pre> $attr = {
    ib_timestampformat =&gt; '%m-%d-%Y %H:%M',
    ib_dateformat =&gt; '%m-%d-%Y',
    ib_timeformat =&gt; '%H:%M',
 };
</pre>
<p>Then, pass it to <b>prepare()</b> method.</p>

<pre> $sth = $dbh-&gt;prepare($stmt, $attr);
 # followed by execute() and fetch(), or:
 $res = $dbh-&gt;selectall_arrayref($stmt, $attr);
</pre> <h3>Can I set the date/time formatting attributes between prepare and fetch?</h3>
<p>No. &quot;ib_dateformat&quot;, &quot;ib_timeformat&quot;, and &quot;ib_timestampformat&quot; can only be set during $sth-&gt;prepare. If this is a problem to you, let me know, and probably I'll add this capability for the next release.</p> <h3>Can I change ib_dialect after DBI-&gt;connect ?</h3>
<p>No. If this is a problem to you, let me know, and probably I'll add this capability for the next release.</p> <h2>OBSOLETE FEATURES</h2>
<dl> 
<dt>Private Method</dt> 
<dd>set_tx_param() is obsoleted by ib_set_tx_param().</dd>
</dl> <h2>TESTED PLATFORMS</h2> <h3>Clients</h3>
<dl> 
<dt>Linux</dt> 
 
<dt>FreeBSD</dt> 
 
<dt>Solaris</dt> 
 
<dt>Win32</dt> 

</dl> <h3>Servers</h3>
<dl> 
<dt>Firebird 2.5.x SS , SC and Classic for Linux (32 bits and 64)</dt> 
 
<dt>Firebird 2.5.x for Windows, FreeBSD, Solaris</dt> 

</dl> <h2>AUTHORS</h2>
<ul> <li>DBI by Tim Bunce &lt;Tim.Bunce@pobox.com&gt;</li> <li>DBD::Firebird by Edwin Pratomo &lt;edpratomo@cpan.org&gt;, Daniel Ritz &lt;daniel.ritz@gmx.ch&gt; and many others. See &quot;COPYRIGHT &amp; LICENSE&quot;. <p>This module is originally based on the work of Bill Karwin's IBPerl.</p> </li>
</ul> <h2>BUGS/LIMITATIONS</h2>
<p>Please report bugs and feature suggestions using http://rt.cpan.org/Public/Dist/Display.html?Name=DBD-Firebird .</p>
<p>This module doesn't work with MSWin32 ActivePerl iThreads, and its emulated fork. Tested with MSWin32 ActivePerl build 809 (Perl 5.8.3). The whole process will block in unpredictable manner.</p>
<p>Under Linux, this module has been tested with several different iThreads enabled Perl releases.</p>
<p>No problem occurred so far.. until you try to share a DBI handle ;-)</p>
<p>But if you plan to use thread, you'd better use the latest stable version of Perl</p>
<p>On FreeBSD you need a Perl compiled with thread support.</p>
<p>Limitations:</p>
<ul> <li>Arrays are not (yet) supported</li> <li>Read/Write BLOB fields block by block not (yet) supported. The maximum size of a BLOB read/write is hardcoded to about 1 MB.</li> <li>service manager API is not supported.</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dbi/">DBI</a></b>(3).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (c) 2010- 2012 Popa Adrian Marius &lt;mapopa@gmail.com&gt;</dt> 
 
<dt>Copyright (c) 2011- 2012 Stefan Suciu &lt;stefbv70@gmail.com&gt;</dt> 
 
<dt>Copyright (c) 2011-2015, 2017, 2024, 2025 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 
 
<dt>Copyright (c) 2011 Alexandr Ciornii &lt;alexchorny@gmail.com&gt;</dt> 
 
<dt>Copyright (c) 2010, 2011 Mike Pomraning &lt;mjp@pilcrow.madison.wi.us&gt;</dt> 
 
<dt>Copyright (c) 1999-2008 Edwin Pratomo</dt> 
 
<dt>Portions Copyright (c) 2001-2005 Daniel Ritz</dt> 

</dl>
<p>The DBD::Firebird module is free software. You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>An attempt to enumerate all who have contributed patches (may misses some): Michael Moehle, Igor Klingen, Sergey Skvortsov, Ilya Verlinsky, Pavel Zheltouhov, Peter Wilkinson, Mark D. Anderson, Michael Samanov, Michael Arnett, Flemming Frandsen, Mike Shoyher, Christiaan Lademann.</p>
