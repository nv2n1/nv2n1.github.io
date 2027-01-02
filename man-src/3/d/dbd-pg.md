---
title: "DBD::Pg(3)"
name: "dbd-pg"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-pg/"
description: "DBD::Pg – PostgreSQL database driver for the DBI module"
---

<p>DBD::Pg – PostgreSQL database driver for the DBI module</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBI;
  $dbh = DBI-&gt;connect("dbi:Pg:dbname=$dbname", '', '', {AutoCommit =&gt; 0});
  # The AutoCommit attribute should always be explicitly set
  # For some advanced uses you may need PostgreSQL type values:
  use DBD::Pg qw(:pg_types);
  $dbh-&gt;do('INSERT INTO mytable(a) VALUES (42)');
  $sth = $dbh-&gt;prepare('INSERT INTO mytable(a) VALUES (?)');
  $sth-&gt;execute(42);</code></pre><h2>VERSION</h2>
<p>This documents version 3.20.2 of the DBD::Pg module</p> <h2>DESCRIPTION</h2>
<p>DBD::Pg is a Perl module that works with the DBI module to provide access to PostgreSQL databases.</p> <h2>MODULE DOCUMENTATION</h2>
<p>This documentation describes driver specific behavior and restrictions. It is not supposed to be used as the only reference for the user. In any case consult the <b>DBI</b> documentation first!</p>
<p>Latest DBI documentation.</p> <h2>THE DBI CLASS</h2> <h3>DBI Class Methods</h3>
<p><b><i>connect</i></b><i></i></p>
<p>This method creates a database handle by connecting to a database, and is the DBI equivalent of the &quot;new&quot; method. To connect to a Postgres database with a minimum of parameters, use the following syntax:</p>

<pre>  $dbh = DBI-&gt;connect(&quot;dbi:Pg:dbname=$dbname&quot;, '', '', {AutoCommit =&gt; 0});
</pre>
<p>This connects to the database named in the $dbname variable on the default port (usually 5432) without any user authentication.</p>
<p>The following connect statement shows almost all possible parameters:</p>

<pre>  $dbh = DBI-&gt;connect(&quot;dbi:Pg:dbname=$dbname;host=$host;port=$port;options=$options&quot;,
                      $username,
                      $password,
                      {AutoCommit =&gt; 0, RaiseError =&gt; 1, PrintError =&gt; 0}
                     );
</pre>
<p>Parameters containing unusual characters such as spaces must be wrapped in single quotes around the value, and single quotes and backslashes can be escaped with a backslash, e.g. &quot;dbi:Pg:dbname='\'spacey\' name';host=$host&quot;.</p>
<p>If a parameter is not given, the <b>connect()</b> method will first look for specific environment variables, and then fall back to hard-coded defaults:</p>

<pre>  parameter    environment variable    hard coded default
  ------------------------------------------------------
  host         PGHOST                  local domain socket
  hostaddr     PGHOSTADDR              local domain socket
  port         PGPORT                  5432
  dbname*      PGDATABASE              current userid
  options      PGOPTIONS               (none)
  service      PGSERVICE               (none)
  sslmode      PGSSLMODE               (none)
  $username    PGUSER                  current userid
  $password    PGPASSWORD              (none)
</pre>
<p>* May also use the aliases &quot;db&quot; or &quot;database&quot;</p>
<p>If the username and password values passed via connect() are undefined (as opposed to merely being empty strings), DBI will use the environment variables <i>DBI_USER</i> and <i>DBI_PASS</i> if they exist.</p>
<p>You can also connect by using a service connection file. Service names can be defined in either a per-user service file or a system-wide file. If the same service name exists in both the user and the system file, the user file takes precedence. By default, the per-user service file is named ~/.pg_service.conf. On Microsoft Windows, it is named %APPDATA% \postgresql\.pg_service.conf (where %APPDATA% refers to the Application Data subdirectory in the user's profile). A different file name can be specified by setting the environment variable PGSERVICEFILE. The system-wide file is named <i>pg_service.conf</i>. The location of this file can be controlled by setting the <i>PGSYSCONFDIR</i> environment variable. To use one of the named services within the file, set the name by using either the <i>service</i> parameter or the environment variable <i>PGSERVICE</i>. Note that when connecting this way, only the minimum parameters should be used. For example, to connect to a service named &quot;zephyr&quot;, you could use:</p>

<pre>  $dbh = DBI-&gt;connect(&quot;dbi:Pg:service=zephyr&quot;, '', '');
</pre>
<p>You could also set $ENV{PGSERVICE} to &quot;zephyr&quot; and connect like this:</p>

<pre>  $dbh = DBI-&gt;connect(&quot;dbi:Pg:&quot;, '', '');
</pre>
<p>The format of the <i>pg_service.conf</i> file is simply a bracketed service name, followed by one parameter per line in the format name=value. For example:</p>

<pre>  [zephyr]
  dbname=winds
  user=wisp
  password=W$2Hc00YSgP
  port=6543
</pre>
<p>There are four valid arguments to the <i>sslmode</i> parameter, which controls whether to use SSL to connect to the database:</p>
<ul> <li>disable: SSL connections are never used</li> <li>allow: try non-SSL, then SSL</li> <li>prefer: try SSL, then non-SSL</li> <li>require: connect only with SSL</li> <li>verify-ca: connect only with SSL and verify that the server certificate is issued by a trusted certificate authority (CA)</li> <li>verify-full: connect only with SSL, verify that the server certificate is issued by a trusted CA, and verify that the server host name matches that in the certificate</li>
</ul>
<p>The latter two options are only supported on Postgres version 8.4 or higher.</p>
<p>The <i>sslrootcert</i> parameter can be used to specify the complete path to a file containing the root certificate for the server (&quot;sslrootcert=/path/to/root.crt&quot;) or to use the certificates trusted by your OS (&quot;sslrootcert=system&quot;). Other SSL-related connection parameters also can be specified and may need to be. Refer to the PostgreSQL libpq SSL documentation &lt;https://www.postgresql.org/docs/current/libpq-ssl.html&gt; for the complete list and the latest details on how to configure SSL connections.</p>
<p>For example, to specify that SSL is required for connecting to a host over the network and and to do full verification of the server's certificate, you might specify this:</p>

<pre>  $dbh = DBI-&gt;connect('dbi:Pg:dbname=foo;host=example.com;' .
    'sslmode=verify-full;sslrootcert=system',
    $username,
    $password,
    {AutoCommit =&gt; 0, RaiseError =&gt; 1});
</pre>
<p>You can also connect using sockets in a specific directory. This may be needed if the server you are connecting to has a different default socket directory from the one used to compile DBD::Pg. Use the complete path to the socket directory as the name of the host, like this:</p>

<pre>  $dbh = DBI-&gt;connect('dbi:Pg:dbname=foo;host=/var/tmp/socket',
    $username,
    $password,
    {AutoCommit =&gt; 0, RaiseError =&gt; 1});
</pre>
<p>The attribute hash can also contain a key named &quot;dbd_verbose&quot;, which simply calls &quot;$dbh-&gt;trace('DBD')&quot; after the handle is created. This attribute is not recommended, as it is clearer to simply explicitly call &quot;trace&quot; explicitly in your script.</p>
<p><b><i>connect_cached</i></b><i></i></p>

<pre>  $dbh = DBI-&gt;connect_cached(&quot;dbi:Pg:dbname=$dbname&quot;, $username, $password, \%options);
</pre>
<p>Implemented by DBI, no driver-specific impact.</p>
<p><b><i>data_sources</i></b><i></i></p>

<pre>  @data_sources = $dbh-&gt;data_sources('Pg', \%attr);
  @data_sources = DBI-&gt;data_sources('Pg', \%attr);
</pre>
<p>Returns a list of available databases as DBI connection strings.</p>
<p>Unless the environment variable &quot;DBI_DSN&quot; is set, a connection will be attempted to the database &quot;postgres&quot;. The normal connection environment variables also apply, such as &quot;PGHOST&quot;, &quot;PGPORT&quot;, &quot;DBI_USER&quot;, &quot;DBI_PASS&quot;, and &quot;PGSERVICE&quot;.</p>
<p>The first argument should always be 'Pg'</p>
<p>The second argument is a list of options to append to the resulting connection strings.</p>
<p>For example, to specify an alternate port and host:</p>

<pre>  @data_sources = DBI-&gt;data_sources('Pg', 'port=5824;host=example.com');
</pre> <h3>Methods Common To All Handles</h3>
<p>For all of the methods below, <b>$h</b><b></b> can be either a database handle (<b></b><b>$dbh</b><b></b>) or a statement handle (<b></b><b>$sth</b><b></b>). Note that <i></i><i>$dbh</i><i></i> and <i></i><i>$sth</i><i></i> can be replaced with any variable name you choose: these are just the names most often used. Another common variable used in this documentation is $<i>rv</i>, which stands for &quot;return value&quot;.</p>
<p><b><i>err</i></b><i></i></p>

<pre>  $rv = $h-&gt;err;
</pre>
<p>Returns the error code from the last method called. For the connect method it returns &quot;PQstatus&quot;, which is a number used by <i>libpq</i> (the Postgres connection library). A value of 0 indicates no error (CONNECTION_OK), while any other number indicates a failed connection. The only other number commonly seen is 1 (CONNECTION_BAD). See the libpq documentation for the complete list of return codes.</p>
<p>In all other non-connect methods &quot;$h-&gt;err&quot; returns the &quot;PQresultStatus&quot; of the current handle. This is a number used by libpq and is one of:</p>

<pre>  0  Empty query string
  1  A command that returns no data successfully completed.
  2  A command that returns data successfully completed.
  3  A COPY OUT command is still in progress.
  4  A COPY IN command is still in progress.
  5  A bad response was received from the backend.
  6  A nonfatal error occurred (a notice or warning message)
  7  A fatal error was returned: the last query failed.
</pre>
<p><b><i>errstr</i></b><i></i></p>

<pre>  $str = $h-&gt;errstr;
</pre>
<p>Returns the last error that was reported by Postgres. This message is affected by the pg_errorlevel setting.</p>
<p><b><i>state</i></b><i></i></p>

<pre>  $str = $h-&gt;state;
</pre>
<p>Returns a five-character &quot;SQLSTATE&quot; code. Success is indicated by a 00000 code, which gets mapped to an empty string by DBI. A code of &quot;S8006&quot; indicates a connection failure, usually because the connection to the Postgres server has been lost.</p>
<p>While this method can be called as either &quot;$sth-&gt;state&quot; or &quot;$dbh-&gt;state&quot;, it is usually clearer to always use &quot;$dbh-&gt;state&quot;.</p>
<p>The list of codes used by PostgreSQL can be found at: &lt;http://www.postgresql.org/docs/current/static/errcodes-appendix.html&gt;</p>
<p>Note that these codes are part of the SQL standard and only a small number of them will be used by PostgreSQL.</p>
<p>Common codes:</p>

<pre>  00000 Successful completion
  25P01 No active SQL transaction
  25P02 In failed SQL transaction
  S8006 Connection failure
</pre>
<p><b><i>trace</i></b><i></i></p>

<pre>  $h-&gt;trace($trace_settings);
  $h-&gt;trace($trace_settings, $trace_filename);
  $trace_settings = $h-&gt;trace;
</pre>
<p>Changes the trace settings on a database or statement handle. The optional second argument specifies a file to write the trace information to. If no filename is given, the information is written to <i>STDERR</i>. Note that tracing can be set globally as well by setting &quot;DBI-&gt;trace&quot;, or by using the environment variable <i>DBI_TRACE</i>.</p>
<p>The value is either a numeric level or a named flag. For the flags that DBD::Pg uses, see parse_trace_flag.</p>
<p><b><i>trace_msg</i></b><i></i></p>

<pre>  $h-&gt;trace_msg($message_text);
  $h-&gt;trace_msg($message_text, $min_level);
</pre>
<p>Writes a message to the current trace output (as set by the &quot;trace&quot; method). If a second argument is given, the message is only written if the current tracing level is equal to or greater than the $min_level.</p>
<p><b><i>parse_trace_flag</i></b><i> and </i><b><i>parse_trace_flags</i></b><i></i></p>

<pre>  $h-&gt;trace($h-&gt;parse_trace_flags('SQL|pglibpq'));
  $h-&gt;trace($h-&gt;parse_trace_flags('1|pgstart'));
  ## Simpler:
  $h-&gt;trace('SQL|pglibpq');
  $h-&gt;trace('1|pgstart');
  my $value = DBD::Pg-&gt;parse_trace_flag('pglibpq');
  DBI-&gt;trace($value);
</pre>
<p>The parse_trace_flags method is used to convert one or more named flags to a number which can passed to the &quot;trace&quot; method. DBD::Pg currently supports the DBI-specific flag, &quot;SQL&quot;, as well as the ones listed below.</p>
<p>Flags can be combined by using the parse_trace_flags method, which simply calls &quot;parse_trace_flag&quot; on each item and combines them.</p>
<p>Sometimes you may wish to turn the tracing on before you connect to the database. The second example above shows a way of doing this: the call to &quot;DBD::Pg-&gt;parse_trace_flags&quot; provides a number than can be fed to &quot;DBI-&gt;trace&quot; before you create a database handle.</p>
<p>DBD::Pg supports the following trace flags:</p>
<dl> 
<dt>SQL</dt> 
<dd>Outputs all SQL statements. Note that the output provided will not necessarily be in a form suitable to passing directly to Postgres, as server-side prepared statements are used extensively by DBD::Pg. For maximum portability of output (but with a potential performance hit), use with &quot;$dbh-&gt;{pg_server_prepare} = 0&quot;.</dd> 
<dt>DBD</dt> 
<dd>Turns on all non-DBI flags, in other words, only the ones that are specific to DBD::Pg (all those below which start with the letters 'pg').</dd> 
<dt>pglibpq</dt> 
<dd>Outputs the name of each libpq function (without arguments) immediately before running it. This is a good way to trace the flow of your program at a low level. This information is also output if the trace level is set to 4 or greater.</dd> 
<dt>pgstart</dt> 
<dd>Outputs the name of each internal DBD::Pg function, and other information such as the function arguments or important global variables, as each function starts. This information is also output if the trace level is set to 4 or greater.</dd> 
<dt>pgend</dt> 
<dd>Outputs a simple message at the very end of each internal DBD::Pg function. This is also output if the trace level is set to 4 or greater.</dd> 
<dt>pgprefix</dt> 
<dd>Forces each line of trace output to begin with the string <b>&quot;dbdpg: &quot;</b><b></b>. This helps to differentiate it from the normal DBI trace output.</dd> 
<dt>pglogin</dt> 
<dd>Outputs a message showing the connection string right before a new database connection is attempted, a message when the connection was successful, and a message right after the database has been disconnected. Also output if trace level is 5 or greater.</dd>
</dl>
<p>See the DBI section on TRACING for more information.</p>
<p><b><i>func</i></b><i></i></p>
<p>DBD::Pg uses the &quot;func&quot; method to support a variety of functions. Note that the name of the function comes <i>last</i>, after the arguments.</p>
<dl> 
<dt>table_attributes</dt> 
<dd> <pre>  $attrs = $dbh-&gt;func($table, 'table_attributes');
    </pre> <p>Use of the tables_attributes function is no longer recommended. Instead, you can use the more portable &quot;column_info&quot; and &quot;primary_key&quot; methods to access the same information.</p> <p>The table_attributes method returns, for the given table argument, a reference to an array of hashes, each of which contains the following keys:</p>  <pre>  NAME        attribute name
  TYPE        attribute type
  SIZE        attribute size (-1 for variable size)
  NULLABLE    flag nullable
  DEFAULT     default value
  CONSTRAINT  constraint
  PRIMARY_KEY flag is_primary_key
  REMARKS     attribute description
    </pre> </dd> 
<dt>pg_lo_creat</dt> 
<dd> <pre>  $lobjId = $dbh-&gt;pg_lo_creat($mode);
    </pre> <p>Creates a new large object and returns the object-id. $mode is a bitmask describing read and write access to the new object. This setting is ignored since Postgres version 8.1. For backwards compatibility, however, you should set a valid mode anyway (see &quot;pg_lo_open&quot; for a list of valid modes).</p> <p>Upon failure it returns &quot;undef&quot;. This function cannot be used if AutoCommit is enabled.</p> <p>The old way of calling large objects functions is deprecated: $dbh-&gt;func(.., 'lo_);</p> </dd> 
<dt>pg_lo_open</dt> 
<dd> <pre>  $lobj_fd = $dbh-&gt;pg_lo_open($lobjId, $mode);
    </pre> <p>Opens an existing large object and returns an object-descriptor for use in subsequent &quot;pg_lo_*&quot; calls. $mode is a bitmask describing read and write access to the opened object. It may be one of:</p>  <pre>  $dbh-&gt;{pg_INV_READ}
  $dbh-&gt;{pg_INV_WRITE}
  $dbh-&gt;{pg_INV_READ} | $dbh-&gt;{pg_INV_WRITE}
    </pre> <p>&quot;pg_INV_WRITE&quot; and &quot;pg_INV_WRITE | pg_INV_READ&quot; modes are identical; in both modes, the large object can be read from or written to. Reading from the object will provide the object as written in other committed transactions, along with any writes performed by the current transaction. Objects opened with &quot;pg_INV_READ&quot; cannot be written to. Reading from this object will provide the stored data at the time of the transaction snapshot which was active when &quot;pg_lo_write&quot; was called.</p> <p>Returns &quot;undef&quot; upon failure. Note that 0 is a perfectly correct (and common) object descriptor! This function cannot be used if AutoCommit is enabled.</p> </dd> 
<dt>pg_lo_write</dt> 
<dd> <pre>  $nbytes = $dbh-&gt;pg_lo_write($lobj_fd, $buffer, $len);
    </pre> <p>Writes $len bytes of $buffer into the large object $lobj_fd. Returns the number of bytes written and &quot;undef&quot; upon failure. This function cannot be used if AutoCommit is enabled.</p> </dd> 
<dt>pg_lo_read</dt> 
<dd> <pre>  $nbytes = $dbh-&gt;pg_lo_read($lobj_fd, $buffer, $len);
    </pre> <p>Reads $len bytes into $buffer from large object $lobj_fd. Returns the number of bytes read and &quot;undef&quot; upon failure. This function cannot be used if AutoCommit is enabled.</p> </dd> 
<dt>pg_lo_lseek</dt> 
<dd> <pre>  $loc = $dbh-&gt;pg_lo_lseek($lobj_fd, $offset, $whence);
    </pre> <p>Changes the current read or write location on the large object $obj_id. Currently $whence can only be 0 (which is L_SET). Returns the current location and &quot;undef&quot; upon failure. This function cannot be used if AutoCommit is enabled.</p> </dd> 
<dt>pg_lo_lseek64</dt> 
<dd>Backwards compatible alias for &quot;pg_lo_lseek&quot;. Since DBD::Pg 3.16, that method handles 64-bit offsets if supported by the Perl and PostgreSQL versions in use.</dd> 
<dt>pg_lo_tell</dt> 
<dd> <pre>  $loc = $dbh-&gt;pg_lo_tell($lobj_fd);
    </pre> <p>Returns the current read or write location on the large object $lobj_fd and &quot;undef&quot; upon failure. This function cannot be used if AutoCommit is enabled.</p> </dd> 
<dt>pg_lo_tell64</dt> 
<dd>Backwards compatible alias for &quot;pg_lo_tell&quot;. Since DBD::Pg 3.16, that method handles 64-bit offsets if supported by the Perl and PostgreSQL versions in use.</dd> 
<dt>pg_lo_truncate</dt> 
<dd> <pre>  $loc = $dbh-&gt;pg_lo_truncate($lobj_fd, $len);
    </pre> <p>Truncates the given large object to the new size. Returns &quot;undef&quot; on failure, and 0 on success. This function cannot be used if AutoCommit is enabled.</p> </dd> 
<dt>pg_lo_truncate64</dt> 
<dd>Backwards compatible alias for &quot;pg_lo_truncate&quot;. Since DBD::Pg 3.16, that method handles 64-bit offsets if supported by the Perl and PostgreSQL versions in use.</dd> 
<dt>pg_lo_close</dt> 
<dd> <pre>  $lobj_fd = $dbh-&gt;pg_lo_close($lobj_fd);
    </pre> <p>Closes an existing large object. Returns true upon success and false upon failure. This function cannot be used if AutoCommit is enabled.</p> </dd> 
<dt>pg_lo_unlink</dt> 
<dd> <pre>  $ret = $dbh-&gt;pg_lo_unlink($lobjId);
    </pre> <p>Deletes an existing large object. Returns true upon success and false upon failure. This function cannot be used if AutoCommit is enabled.</p> </dd> 
<dt>pg_lo_import</dt> 
<dd> <pre>  $lobjId = $dbh-&gt;pg_lo_import($filename);
    </pre> <p>Imports a Unix file as a large object and returns the object id of the new object or &quot;undef&quot; upon failure.</p> </dd> 
<dt>pg_lo_import_with_oid</dt> 
<dd> <pre>  $lobjId = $dbh-&gt;pg_lo_import($filename, $OID);
    </pre> <p>Same as pg_lo_import, but attempts to use the supplied OID as the large object number. If this number is 0, it falls back to the behavior of pg_lo_import (which assigns the next available OID).</p> <p>This is only available when DBD::Pg is compiled against a Postgres server version 8.4 or later.</p> </dd> 
<dt>pg_lo_export</dt> 
<dd> <pre>  $ret = $dbh-&gt;pg_lo_export($lobjId, $filename);
    </pre> <p>Exports a large object into a Unix file. Returns false upon failure, true otherwise.</p> </dd> 
<dt>getfd</dt> 
<dd> <pre>  $fd = $dbh-&gt;func('getfd');
    </pre> <p>Deprecated, use $dbh-&gt;{pg_socket} instead.</p> </dd>
</dl>
<p><b><i>private_attribute_info</i></b><i></i></p>

<pre>  $hashref = $dbh-&gt;private_attribute_info();
  $hashref = $sth-&gt;private_attribute_info();
</pre>
<p>Returns a hash of all private attributes used by DBD::Pg, for either a database or a statement handle. Currently, all the hash values are undef.</p> <h2>ATTRIBUTES COMMON TO ALL HANDLES</h2>
<p><b><i>InactiveDestroy</i></b><i> (boolean)</i></p>
<p>If set to true, then the &quot;disconnect&quot; method will not be automatically called when the database handle goes out of scope. This is required if you are forking, and even then you must tread carefully and ensure that either the parent or the child (but not both!) handles all database calls from that point forwards, so that messages from the Postgres backend are only handled by one of the processes. If you don't set things up properly, you will see messages such as &quot;<i>server closed the connection unexpectedly</i>&quot;, and &quot;<i>message type 0x32 arrived from server while idle</i>&quot;. The best solution is to either have the child process reconnect to the database with a fresh database handle, or to rewrite your application not to use forking. See the section on &quot;Asynchronous Queries&quot; for a way to have your script continue to work while the database is processing a request.</p>
<p><b><i>AutoInactiveDestroy</i></b><i> (boolean)</i></p>
<p>The InactiveDestroy attribute, described above, needs to be explicitly set in the child process after a fork. If the code that performs the fork is in a third party module such as Sys::Syslog, this can present a problem. Use AutoInactiveDestroy to get around this problem.</p>
<p><b><i>RaiseError</i></b><i> (boolean, inherited)</i></p>
<p>Forces errors to always raise an exception. Although it defaults to off, it is recommended that this be turned on, as the alternative is to check the return value of every method (prepare, execute, fetch, etc.) manually, which is easy to forget to do.</p>
<p><b><i>PrintError</i></b><i> (boolean, inherited)</i></p>
<p>Forces database errors to also generate warnings, which can then be filtered with methods such as locally redefining <i>$SIG</i><i>{__WARN__}</i> or using modules such as &quot;CGI::Carp&quot;. This attribute is on by default.</p>
<p><b><i>ShowErrorStatement</i></b><i> (boolean, inherited)</i></p>
<p>Appends information about the current statement to error messages. If placeholder information is available, adds that as well. Defaults to false.</p>
<p>Note that this will not work when using &quot;do&quot; without any arguments.</p>
<p><b><i>Warn</i></b><i> (boolean, inherited)</i></p>
<p>Enables warnings. This is on by default, and should only be turned off in a local block for a short a time only when absolutely needed.</p>
<p><b><i>Executed</i></b><i> (boolean, read-only)</i></p>
<p>Indicates if a handle has been executed. For database handles, this value is true after the &quot;do&quot; method has been called, or when one of the child statement handles has issued an &quot;execute&quot;. Issuing a &quot;commit&quot; or &quot;rollback&quot; always resets the attribute to false for database handles. For statement handles, any call to &quot;execute&quot; or its variants will flip the value to true for the lifetime of the statement handle.</p>
<p><b><i>TraceLevel</i></b><i> (integer, inherited)</i></p>
<p>Sets the trace level, similar to the &quot;trace&quot; method. See the sections on &quot;trace&quot; and parse_trace_flag for more details.</p>
<p><b><i>Active</i></b><i> (boolean, read-only)</i></p>
<p>Indicates if a handle is active or not. For database handles, this indicates if the database has been disconnected or not. For statement handles, it indicates if all the data has been fetched yet or not. Use of this attribute is not encouraged.</p>
<p><b><i>Kids</i></b><i> (integer, read-only)</i></p>
<p>Returns the number of child processes created for each handle type. For a driver handle, indicates the number of database handles created. For a database handle, indicates the number of statement handles created. For statement handles, it always returns zero, because statement handles do not create kids.</p>
<p><b><i>ActiveKids</i></b><i> (integer, read-only)</i></p>
<p>Same as &quot;Kids&quot;, but only returns those that are active.</p>
<p><b><i>CachedKids</i></b><i> (hash ref)</i></p>
<p>Returns a hashref of handles. If called on a database handle, returns all statement handles created by use of the &quot;prepare_cached&quot; method. If called on a driver handle, returns all database handles created by the &quot;connect_cached&quot; method.</p>
<p><b><i>ChildHandles</i></b><i> (array ref)</i></p>
<p>Implemented by DBI, no driver-specific impact.</p>
<p><b><i>PrintWarn</i></b><i> (boolean, inherited)</i></p>
<p>Implemented by DBI, no driver-specific impact.</p>
<p><b><i>HandleError</i></b><i> (boolean, inherited)</i></p>
<p>Implemented by DBI, no driver-specific impact.</p>
<p><b><i>HandleSetErr</i></b><i> (code ref, inherited)</i></p>
<p>Implemented by DBI, no driver-specific impact.</p>
<p><b><i>ErrCount</i></b><i> (unsigned integer)</i></p>
<p>Implemented by DBI, no driver-specific impact.</p>
<p><b><i>FetchHashKeyName</i></b><i> (string, inherited)</i></p>
<p>Implemented by DBI, no driver-specific impact.</p>
<p><b><i>ChopBlanks</i></b><i> (boolean, inherited)</i></p>
<p>Supported by DBD::Pg as proposed by DBI. This method is similar to the SQL function &quot;RTRIM&quot;.</p>
<p><b><i>Taint</i></b><i> (boolean, inherited)</i></p>
<p>Implemented by DBI, no driver-specific impact.</p>
<p><b><i>TaintIn</i></b><i> (boolean, inherited)</i></p>
<p>Implemented by DBI, no driver-specific impact.</p>
<p><b><i>TaintOut</i></b><i> (boolean, inherited)</i></p>
<p>Implemented by DBI, no driver-specific impact.</p>
<p><b><i>Profile</i></b><i> (inherited)</i></p>
<p>Implemented by DBI, no driver-specific impact.</p>
<p><b><i>Type</i></b><i> (scalar)</i></p>
<p>Returns &quot;dr&quot; for a driver handle, &quot;db&quot; for a database handle, and &quot;st&quot; for a statement handle. Should be rarely needed.</p>
<p><b><i>LongReadLen</i></b><i></i></p>
<p>Not used by DBD::Pg</p>
<p><b><i>LongTruncOk</i></b><i></i></p>
<p>Not used by DBD::Pg</p>
<p><b><i>CompatMode</i></b><i></i></p>
<p>Not used by DBD::Pg</p> <h2>DBI DATABASE HANDLE OBJECTS</h2> <h3>Database Handle Methods</h3>
<p><b><i>selectall_arrayref</i></b><i></i></p>

<pre>  $ary_ref = $dbh-&gt;selectall_arrayref($sql);
  $ary_ref = $dbh-&gt;selectall_arrayref($sql, \%attr);
  $ary_ref = $dbh-&gt;selectall_arrayref($sql, \%attr, @bind_values);
</pre>
<p>Returns a reference to an array containing the rows returned by preparing and executing the SQL string. See the DBI documentation for full details.</p>
<p><b><i>selectall_hashref</i></b><i></i></p>

<pre>  $hash_ref = $dbh-&gt;selectall_hashref($sql, $key_field);
</pre>
<p>Returns a reference to a hash containing the rows returned by preparing and executing the SQL string. See the DBI documentation for full details.</p>
<p><b><i>selectcol_arrayref</i></b><i></i></p>

<pre>  $ary_ref = $dbh-&gt;selectcol_arrayref($sql, \%attr, @bind_values);
</pre>
<p>Returns a reference to an array containing the first column from each rows returned by preparing and executing the SQL string. It is possible to specify exactly which columns to return. See the DBI documentation for full details.</p>
<p><b><i>prepare</i></b><i></i></p>

<pre>  $sth = $dbh-&gt;prepare($statement, \%attr);
</pre>
<p>WARNING: DBD::Pg now (as of version 1.40) uses true prepared statements by sending them to the backend to be prepared by the Postgres server. Statements that were legal before may no longer work. See below for details.</p>
<p>The prepare method prepares a statement for later execution. PostgreSQL supports prepared statements, which enables DBD::Pg to only send the query once, and simply send the arguments for every subsequent call to &quot;execute&quot;. DBD::Pg can use these server-side prepared statements, or it can just send the entire query to the server each time. The best way is automatically chosen for each query. This will be sufficient for most users: keep reading for a more detailed explanation and some optional flags.</p>
<p>Queries that do not begin with the word &quot;SELECT&quot;, &quot;INSERT&quot;, &quot;UPDATE&quot;, or &quot;DELETE&quot; are never sent as server-side prepared statements.</p>
<p>Deciding whether or not to use prepared statements depends on many factors, but you can force them to be used or not used by using the pg_server_prepare attribute when calling &quot;prepare&quot;. Setting this to false means to never use prepared statements. Setting pg_server_prepare to true means that prepared statements should be used whenever possible. This is the default.</p>
<p>The pg_server_prepare attribute can also be set at connection time like so:</p>

<pre>  $dbh = DBI-&gt;connect($DBNAME, $DBUSER, $DBPASS,
                      { AutoCommit =&gt; 0,
                        RaiseError =&gt; 1,
                        pg_server_prepare =&gt; 0,
                      });
</pre>
<p>or you may set it after your database handle is created:</p>

<pre>  $dbh-&gt;{pg_server_prepare} = 1;
</pre>
<p>To enable it for just one particular statement:</p>

<pre>  $sth = $dbh-&gt;prepare(&quot;SELECT id FROM mytable WHERE val = ?&quot;,
                       { pg_server_prepare =&gt; 1 });
</pre>
<p>You can even toggle between the two as you go:</p>

<pre>  $sth-&gt;{pg_server_prepare} = 1;
  $sth-&gt;execute(22);
  $sth-&gt;{pg_server_prepare} = 0;
  $sth-&gt;execute(44);
  $sth-&gt;{pg_server_prepare} = 1;
  $sth-&gt;execute(66);
</pre>
<p>In the above example, the first execute will use the previously prepared statement. The second execute will not, but will build the query into a single string and send it to the server. The third one will act like the first and only send the arguments. Even if you toggle back and forth, a statement is only prepared once.</p>
<p>Using prepared statements is in theory quite a bit faster: not only does the PostgreSQL backend only have to prepare the query only once, but DBD::Pg no longer has to worry about quoting each value before sending it to the server.</p>
<p>However, there are some drawbacks. The server cannot always choose the ideal parse plan because it will not know the arguments before hand. But for most situations in which you will be executing similar data many times, the default plan will probably work out well. Programs such as PgBouncer which cache connections at a low level should not use prepared statements via DBD::Pg, or must take extra care in the application to account for the fact that prepared statements are not shared across database connections. Further discussion on this subject is beyond the scope of this documentation: please consult the pgsql-performance mailing list, &lt;http://archives.postgresql.org/pgsql-performance/&gt;</p>
<p>Only certain commands will be sent to a server-side prepare: currently these include &quot;SELECT&quot;, &quot;INSERT&quot;, &quot;UPDATE&quot;, and &quot;DELETE&quot;. DBD::Pg uses a simple naming scheme for the prepared statements themselves: <b>dbdpg_XY_Z</b>, where <b>Y</b> is the current PID, <b>X</b> is either 'p' or 'n' (depending on if the PID is a positive or negative number), and <b>Z</b> is a number that starts at 1 and increases each time a new statement is prepared. This number is tracked at the database handle level, so multiple statement handles will not collide.</p>
<p>You cannot send more than one command at a time in the same prepare command (by separating them with semi-colons) when using server-side prepares.</p>
<p>The actual &quot;PREPARE&quot; is usually not performed until the first execute is called, due to the fact that information on the data types (provided by &quot;bind_param&quot;) may be provided after the prepare but before the execute.</p>
<p>A server-side prepare may happen before the first &quot;execute&quot;, but only if the server can handle the server-side prepare, and the statement contains no placeholders. It will also be prepared if the pg_prepare_now attribute is passed in and set to a true value. Similarly, the pg_prepare_now attribute can be set to 0 to ensure that the statement is <b>not</b> prepared immediately, although the cases in which you would want this are very rare. Finally, you can set the default behavior of all prepare statements by setting the pg_prepare_now attribute on the database handle:</p>

<pre>  $dbh-&gt;{pg_prepare_now} = 1;
</pre>
<p>The following two examples will be prepared right away:</p>

<pre>  $sth-&gt;prepare(&quot;SELECT 123&quot;); ## no placeholders
  $sth-&gt;prepare(&quot;SELECT 123, ?&quot;, {pg_prepare_now =&gt; 1});
</pre>
<p>The following two examples will NOT be prepared right away:</p>

<pre>  $sth-&gt;prepare(&quot;SELECT 123, ?&quot;); ## has a placeholder
  $sth-&gt;prepare(&quot;SELECT 123&quot;, {pg_prepare_now =&gt; 0});
</pre>
<p>There are times when you may want to prepare a statement yourself. To do this, simply send the &quot;PREPARE&quot; statement directly to the server (e.g. with the &quot;do&quot; method). Create a statement handle and set the prepared name via the pg_prepare_name attribute. The statement handle can be created with a dummy statement, as it will not be executed. However, it should have the same number of placeholders as your prepared statement. Example:</p>

<pre>  $dbh-&gt;do('PREPARE mystat AS SELECT COUNT(*) FROM pg_class WHERE reltuples &lt; ?');
  $sth = $dbh-&gt;prepare('SELECT ?');
  $sth-&gt;bind_param(1, 1, SQL_INTEGER);
  $sth-&gt;{pg_prepare_name} = 'mystat';
  $sth-&gt;execute(123);
</pre>
<p>The above will run the equivalent of this query on the backend:</p>

<pre>  EXECUTE mystat(123);
</pre>
<p>which is the equivalent of:</p>

<pre>  SELECT COUNT(*) FROM pg_class WHERE reltuples &lt; 123;
</pre>
<p>You can force DBD::Pg to send your query directly to the server by adding the pg_direct attribute to your prepare call. This is not recommended, but is added just in case you need it.</p>
<p><b>Placeholders</b></p>
<p>There are three types of placeholders that can be used in DBD::Pg. The first is the &quot;question mark&quot; type, in which each placeholder is represented by a single question mark character. This is the method recommended by the DBI specs and is the most portable. Each question mark is internally replaced by a &quot;dollar sign number&quot; in the order in which they appear in the query (important when using &quot;bind_param&quot;).</p>
<p>The second type of placeholder is &quot;dollar sign numbers&quot;. This is the method that Postgres uses internally and is overall probably the best method to use if you do not need compatibility with other database systems. DBD::Pg, like PostgreSQL, allows the same number to be used more than once in the query. Numbers must start with &quot;1&quot; and increment by one value (but can appear in any order within the query). If the same number appears more than once in a query, it is treated as a single parameter and all instances are replaced at once. Examples:</p>
<p>Not legal:</p>

<pre>  $SQL = 'SELECT count(*) FROM pg_class WHERE relpages &gt; $2'; # Does not start with 1
  $SQL = 'SELECT count(*) FROM pg_class WHERE relpages BETWEEN $1 AND $3'; # Missing 2
</pre>
<p>Legal:</p>

<pre>  $SQL = 'SELECT count(*) FROM pg_class WHERE relpages &gt; $1';
  $SQL = 'SELECT count(*) FROM pg_class WHERE relpages BETWEEN $1 AND $2';
  $SQL = 'SELECT count(*) FROM pg_class WHERE relpages BETWEEN $2 AND $1'; # legal but confusing
  $SQL = 'SELECT count(*) FROM pg_class WHERE relpages BETWEEN $1 AND $2 AND reltuples &gt; $1';
  $SQL = 'SELECT count(*) FROM pg_class WHERE relpages &gt; $1 AND reltuples &gt; $1';
</pre>
<p>In the final statement above, DBI thinks there is only one placeholder, so this statement will replace both placeholders:</p>

<pre>  $sth-&gt;bind_param(1, 2045);
</pre>
<p>While a simple execute with no bind_param calls requires only a single argument as well:</p>

<pre>  $sth-&gt;execute(2045);
</pre>
<p>The final placeholder type is &quot;named parameters&quot; in the format &quot;:foo&quot;. While this syntax is supported by DBD::Pg, its use is discouraged in favor of dollar-sign numbers.</p>
<p>The different types of placeholders cannot be mixed within a statement, but you may use different ones for each statement handle you have. This is confusing at best, so stick to one style within your program.</p>
<p>If your queries use operators that contain question marks (e.g. some of the native Postgres geometric operators and JSON operators) or array slices (e.g. &quot;data[100:300]&quot;), there are methods to instruct DBD::Pg to not treat some symbols as placeholders. First, you may simply add a backslash before the start of a placeholder, and DBD::Pg will strip the backslash and not treat the character as a placeholder.</p>
<p>You can also tell DBD::Pg to ignore any non-dollar sign placeholders by setting the pg_placeholder_dollaronly attribute at either the database handle or the statement handle level. Examples:</p>

<pre>  $dbh-&gt;{pg_placeholder_dollaronly} = 1;
  $sth = $dbh-&gt;prepare(q{SELECT * FROM mytable WHERE lseg1 ?# lseg2 AND name = $1});
  $sth-&gt;execute('segname');
</pre>
<p>Alternatively, you can set it at prepare time:</p>

<pre>  $sth = $dbh-&gt;prepare(q{SELECT * FROM mytable WHERE lseg1 ?-| lseg2 AND name = $1},
    {pg_placeholder_dollaronly =&gt; 1});
  $sth-&gt;execute('segname');
</pre>
<p>If your queries use array slices but you still want to use question marks as placeholders, you can tell DBD::Pg to ignore just colon placeholders by setting the &quot;pg_placeholder_nocolons&quot; attribute in the same way. Examples:</p>

<pre>  $dbh-&gt;{pg_placeholder_nocolons} = 1;
  $sth = $dbh-&gt;prepare(q{SELECT array[1:2] FROM mytable WHERE id = ?});
  $sth-&gt;execute(1);
</pre>
<p>Again, you may set it at prepare time as well:</p>

<pre>  $sth = $dbh-&gt;prepare(q{SELECT array[1:2] FROM mytable WHERE id = ?},
    {pg_placeholder_nocolons =&gt; 1});
  $sth-&gt;execute(1);
</pre>
<p>It should be noted that placeholders only work when used outside of a literal string context; i.e., the following examples will <b>not</b> define/use any placeholders due to appearing inside strings within the SQL:</p>

<pre>  $sth = $dbh-&gt;prepare(q{SELECT id FROM mytable WHERE text LIKE '%?'});
  $dbh-&gt;do(q{DO LANGUAGE plpgsql $$ BEGIN RAISE NOTICE ?; END $$}, undef, $message);
</pre>
<p>See the DBI placeholder documentation for more details.</p>
<p><b><i>prepare_cached</i></b><i></i></p>

<pre>  $sth = $dbh-&gt;prepare_cached($statement, \%attr);
</pre>
<p>Implemented by DBI, no driver-specific impact. This method is most useful when using a server that supports server-side prepares, and you have asked the prepare to happen immediately via the pg_prepare_now attribute.</p>
<p><b><i>do</i></b><i></i></p>

<pre>  $rv = $dbh-&gt;do($statement);
  $rv = $dbh-&gt;do($statement, \%attr);
  $rv = $dbh-&gt;do($statement, \%attr, @bind_values);
</pre>
<p>Prepare and execute a single statement. Returns the number of rows affected if the query was successful, returns undef if an error occurred, and returns -1 if the number of rows is unknown or not available. Note that this method will return <b>0E0</b> instead of 0 for 'no rows were affected', in order to always return a true value if no error occurred.</p>
<p>If neither &quot;\%attr&quot; nor @bind_values is given, the query will be sent directly to the server without the overhead of internally creating a statement handle and running prepare and execute, for a measurable speed increase.</p>
<p>Note that an empty statement (a string with no length) will not be passed to the server; if you want a simple test, use &quot;SELECT 123&quot; or the &quot;ping&quot; method.</p>
<p><b><i>last_insert_id</i></b><i></i></p>

<pre>  $rv = $dbh-&gt;last_insert_id(undef, $schema, $table, undef);
  $rv = $dbh-&gt;last_insert_id(undef, $schema, $table, undef, {sequence =&gt; $seqname});
</pre>
<p>Attempts to return the id of the last value to be inserted into a table. You can either provide a sequence name (preferred) or provide a table name with optional schema, and DBD::Pg will attempt to find the sequence itself. The current value of the sequence is returned by a call to the CURRVAL() PostgreSQL function. This will fail if the sequence has not yet been used in the current database connection.</p>
<p>If you do not know the name of the sequence, you can provide a table name and DBD::Pg will attempt to return the correct value. To do this, there must be at least one column in the table with a &quot;NOT NULL&quot; constraint, that has a unique constraint, and which uses a sequence as a default value (either manually, or via the &quot;SERIAL&quot; pseudotype or &quot;GENERATED ... AS IDENTITY&quot;). If more than one column meets these conditions, the primary key will be used. This involves some looking up of things in the system table, so DBD::Pg will cache the sequence name for subsequent calls. If you need to disable this caching for some reason, (such as the sequence name changing), you can control it by adding &quot;pg_cache =&gt; 0&quot; to the final (hashref) argument for last_insert_id.</p>
<p>Please keep in mind that this method is far from foolproof, so make your script use it properly. Specifically, make sure that it is called immediately after the insert, and that the insert does not add a value to the column that is using the sequence as a default value. However, because we are using sequences, you can be sure that the value you got back has not been used by any other process.</p>
<p>Some examples:</p>

<pre>  $dbh-&gt;do('CREATE SEQUENCE lii_seq START 1');
  $dbh-&gt;do(q{CREATE TABLE lii (
    foobar INTEGER NOT NULL UNIQUE DEFAULT nextval('lii_seq'),
    baz VARCHAR)});
  $SQL = 'INSERT INTO lii(baz) VALUES (?)';
  $sth = $dbh-&gt;prepare($SQL);
  for (qw(uno dos tres cuatro)) {
    $sth-&gt;execute($_);
    my $newid = $dbh-&gt;last_insert_id(undef,undef,undef,undef,{sequence=&gt;'lii_seq'});
    print &quot;Last insert id was $newid\n&quot;;
  }
</pre>
<p>If you did not want to worry about the sequence name:</p>

<pre>  $dbh-&gt;do('CREATE TABLE lii2 (
    foobar SERIAL UNIQUE,
    baz VARCHAR)');
  $SQL = 'INSERT INTO lii2(baz) VALUES (?)';
  $sth = $dbh-&gt;prepare($SQL);
  for (qw(uno dos tres cuatro)) {
    $sth-&gt;execute($_);
    my $newid = $dbh-&gt;last_insert_id(undef,undef,&quot;lii2&quot;,undef);
    print &quot;Last insert id was $newid\n&quot;;
  }
</pre>
<p>Alternatively, using &quot;RETURNING&quot;:</p>

<pre>  $dbh-&gt;do('CREATE TABLE lii2 (
    foobar SERIAL UNIQUE,
    baz VARCHAR)');
  $SQL = 'INSERT INTO lii2(baz) VALUES (?) RETURNING foobar';
  $sth = $dbh-&gt;prepare($SQL);
  for (qw(uno dos tres cuatro)) {
    $sth-&gt;execute($_);
    my ($newid) = $sth-&gt;fetchrow_array;
    print &quot;Last insert id was $newid\n&quot;;
  }
</pre>
<p><b><i>commit</i></b><i></i></p>

<pre>  $rv = $dbh-&gt;commit;
</pre>
<p>Issues a COMMIT to the server, indicating that the current transaction is finished and that all changes made will be visible to other processes. If AutoCommit is enabled, then a warning is given and no COMMIT is issued. Returns true on success, false on error. See also the section on &quot;Transactions&quot;.</p>
<p><b><i>rollback</i></b><i></i></p>

<pre>  $rv = $dbh-&gt;rollback;
</pre>
<p>Issues a ROLLBACK to the server, which discards any changes made in the current transaction. If AutoCommit is enabled, then a warning is given and no ROLLBACK is issued. Returns true on success, and false on error. See also the the section on &quot;Transactions&quot;.</p>
<p><b><i>begin_work</i></b><i></i></p>
<p>This method turns on transactions until the next call to &quot;commit&quot; or &quot;rollback&quot;, if AutoCommit is currently enabled. If it is not enabled, calling begin_work will issue an error. Note that the transaction will not actually begin until the first statement after begin_work is called. Example:</p>

<pre>  $dbh-&gt;{AutoCommit} = 1;
  $dbh-&gt;do('INSERT INTO foo VALUES (123)'); ## Changes committed immediately
  $dbh-&gt;begin_work();
  ## Not in a transaction yet, but AutoCommit is set to 0
  $dbh-&gt;do(&quot;INSERT INTO foo VALUES (345)&quot;);
  ## DBD::PG actually issues two statements here:
  ## BEGIN;
  ## INSERT INTO foo VALUES (345)
  ## We are now in a transaction
  $dbh-&gt;commit();
  ## AutoCommit is now set to 1 again
</pre>
<p><b><i>disconnect</i></b><i></i></p>

<pre>  $rv = $dbh-&gt;disconnect;
</pre>
<p>Disconnects from the Postgres database. Any uncommitted changes will be rolled back upon disconnection. It's good policy to always explicitly call commit or rollback at some point before disconnecting, rather than relying on the default rollback behavior.</p>
<p>This method may give warnings about &quot;disconnect invalidates X active statement handle(s)&quot;. This means that you called &quot;$sth-&gt;execute()&quot; but did not finish fetching all the rows from them. To avoid seeing this warning, either fetch all the rows or call &quot;$sth-&gt;finish()&quot; for each executed statement handle.</p>
<p>If the script exits before disconnect is called (or, more precisely, if the database handle is no longer referenced by anything), then the database handle's DESTROY method will call the <b>rollback()</b> and <b>disconnect()</b> methods automatically. It is best to explicitly disconnect rather than rely on this behavior.</p>
<p><b><i>quote</i></b><i></i></p>

<pre>  $rv = $dbh-&gt;quote($value, $data_type);
</pre>
<p>This module implements its own &quot;quote&quot; method. For simple string types, both backslashes and single quotes are doubled. You may also quote arrayrefs and receive a string suitable for passing into Postgres array columns.</p>
<p>If the value contains backslashes, and the server is version 8.1 or higher, then the escaped string syntax will be used (which places a capital E before the first single quote). This syntax is always used when quoting bytea values on servers 8.1 and higher.</p>
<p>The &quot;data_type&quot; argument is optional and should be one of the type constants exported by DBD::Pg (such as PG_BYTEA). In addition to string, bytea, char, bool, and other standard types, the following geometric types are supported: point, line, lseg, box, path, polygon, and circle (PG_POINT, PG_LINE, PG_LSEG, PG_BOX, PG_PATH, PG_POLYGON, and PG_CIRCLE respectively). To quote a Postgres-specific data type, you must use a 'hashref' argument like so:</p>

<pre>  my $quotedval = $dbh-&gt;quote($value, { pg_type =&gt; PG_VARCHAR });
</pre>
<p><b>NOTE:</b> The undocumented (and invalid) support for the &quot;SQL_BINARY&quot; data type is officially deprecated. Use &quot;PG_BYTEA&quot; with bind_param() instead:</p>

<pre>  $rv = $sth-&gt;bind_param($param_num, $bind_value,
                         { pg_type =&gt; PG_BYTEA });
</pre>
<p><b><i>quote_identifier</i></b><i></i></p>

<pre>  $string = $dbh-&gt;quote_identifier( $name );
  $string = $dbh-&gt;quote_identifier( undef, $schema, $table);
</pre>
<p>Returns a quoted version of the supplied string, which is commonly a schema, table, or column name. The three argument form will return the schema and the table together, separated by a dot. Examples:</p>

<pre>  print $dbh-&gt;quote_identifier('grapefruit'); ## Prints: &quot;grapefruit&quot;
  print $dbh-&gt;quote_identifier('juicy fruit'); ## Prints: &quot;juicy fruit&quot;
  print $dbh-&gt;quote_identifier(undef, 'public', 'pg_proc');
  ## Prints: &quot;public&quot;.&quot;pg_proc&quot;
</pre>
<p><b><i>pg_notifies</i></b><i></i></p>

<pre>  $ret = $dbh-&gt;pg_notifies;
</pre>
<p>Looks for any asynchronous notifications received and returns either &quot;undef&quot; or a reference to a three-element array consisting of an event name, the PID of the backend that sent the NOTIFY command, and the optional payload string. Note that this does not check if the connection to the database is still valid first - for that, use the &quot;ping&quot; method. You may need to commit if not in autocommit mode - new notices will not be picked up while in the middle of a transaction. An example:</p>

<pre>  $dbh-&gt;do(&quot;LISTEN abc&quot;);
  $dbh-&gt;do(&quot;LISTEN def&quot;);
  ## Hang around until we get the message we want
  LISTENLOOP: {
    while (my $notify = $dbh-&gt;pg_notifies) {
      my ($name, $pid, $payload) = @$notify;
      print qq{I received notice &quot;$name&quot; from PID $pid, payload was &quot;$payload&quot;\n};
      ## Do something based on the notice received
    }
    $dbh-&gt;ping() or die qq{Ping failed!};
    $dbh-&gt;commit();
    sleep(5);
    redo;
  }
</pre>
<p>Payloads will always be an empty string unless you are connecting to a Postgres server version 9.0 or higher.</p>
<p><b><i>ping</i></b><i></i></p>

<pre>  $rv = $dbh-&gt;ping;
</pre>
<p>The &quot;ping&quot; method determines if there is a working connection to an active database server. It does this by sending a small query to the server, currently <b>'DBD::Pg ping test v3.20.2'</b>. It returns 0 (false) if the connection is not valid, otherwise it returns a positive number (true). It should never throw an exception. The value returned indicates the current state:</p>

<pre>  Value    Meaning
  --------------------------------------------------
    1      Database is idle (not in a transaction)
    2      Database is active, there is a command in progress (usually seen after a COPY command)
    3      Database is idle within a transaction
    4      Database is idle, within a failed transaction
</pre>
<p>Additional information on why a handle is not valid can be obtained by using the &quot;pg_ping&quot; method.</p>
<p><b><i>pg_ping</i></b><i></i></p>

<pre>  $rv = $dbh-&gt;pg_ping;
</pre>
<p>This is a DBD::Pg-specific extension to the &quot;ping&quot; method. This will check the validity of a database handle in exactly the same way as &quot;ping&quot;, but instead of returning a 0 for an invalid connection, it will return a negative number. So in addition to returning the positive numbers documented for &quot;ping&quot;, it may also return the following:</p>

<pre>  Value    Meaning
  --------------------------------------------------
   -1      There is no connection to the database at all (e.g. after disconnect)
   -2      An unknown transaction status was returned (e.g. after forking)
   -3      The test query failed (PQexec returned null)
   -4      PQstatus returned a CONNECTION_BAD
</pre>
<p><b><i>pg_error_field</i></b><i></i></p>

<pre>  $value = $dbh-&gt;pg_error_field('context');
</pre>
<p>The <b>pg_error_field</b> returns specific information about the last error that occurred. It needs to be called as soon as possible after an error occurs, as any other query sent to Postgres (via $dbh or $sth) will reset all the error information. Note that this is called at the database handle ($dbh) level, but can return errors that occurred via both database handles (e.g. $dbh-&gt;do) and statement handles (e.g. $sth-&gt;execute). It takes a single argument, indicating which field to return. The value returned will be undef if the previous command was not an error, or if the field is not applicable to the current error.</p>
<p>The canonical list of field types can be found at:</p>
<p>&lt;https://www.postgresql.org/docs/current/libpq-exec.html#LIBPQ-PQRESULTERRORFIELD&gt;</p>
<p>The literal names on that page can be used (e.g. <b>PG_DIAG_STATEMENT_HINT</b>), but lowercase is accepted too, as well as the following abbreviated forms:</p>
<dl> 
<dt>severity</dt> 
 
<dt>severity_nonlocal (only for Postgres 10 and above)</dt> 
 
<dt>state</dt> 
 
<dt>primary</dt> 
 
<dt>detail (does not work well for Postgres &lt; 9.2)</dt> 
 
<dt>hint</dt> 
 
<dt>statement_position</dt> 
 
<dt>internal_position</dt> 
 
<dt>internal_query</dt> 
 
<dt>context</dt> 
 
<dt>schema (only for Postgres 9.3 and above)</dt> 
 
<dt>table (only for Postgres 9.3 and above)</dt> 
 
<dt>column (only for Postgres 9.3 and above)</dt> 
 
<dt>type (only for Postgres 9.3 and above)</dt> 
 
<dt>constraint (only for Postgres 9.3 and above)</dt> 
 
<dt>source_file</dt> 
 
<dt>source_line</dt> 
 
<dt>source_function</dt> 

</dl>
<p><b><i>get_info</i></b><i></i></p>

<pre>  $value = $dbh-&gt;get_info($info_type);
</pre>
<p>Supports a very large set (&gt; 250) of the information types, including the minimum recommended by DBI.</p>
<p>Items of note:</p>
<dl> 
<dt>SQL_KEYWORDS</dt> 
<dd>This returns all items reserved by Postgres but NOT reserved by SQL:2011 standard. See: <p>http://www.postgresql.org/docs/current/static/sql-keywords-appendix.htm</p> </dd>
</dl>
<p><b><i>table_info</i></b><i></i></p>

<pre>  $sth = $dbh-&gt;table_info(undef, $schema, $table, $type);
</pre>
<p>Returns all tables and views visible to the current user. The schema and table arguments will do a &quot;LIKE&quot; search if a percent sign (&quot;%&quot;) or an underscore (&quot;_&quot;) is detected in the argument. The $type argument accepts any comma-separated combination of &quot;TABLE&quot;, &quot;VIEW&quot;, &quot;SYSTEM TABLE&quot;, &quot;SYSTEM VIEW&quot;, &quot;MATERIALIZED VIEW&quot;, &quot;SYSTEM MATERIALIZED VIEW&quot;, &quot;FOREIGN TABLE&quot;, &quot;SYSTEM FOREIGN TABLE&quot;, or &quot;LOCAL TEMPORARY&quot;. (Using all is the default action.)</p>
<p>Note that a statement handle is returned, and not a direct list of tables. See the examples below for ways to handle this.</p>
<p>The following fields are returned:</p>
<p><b>TABLE_CAT</b>: The name of the database that the table or view is in (always the current database).</p>
<p><b>TABLE_SCHEM</b>: The name of the schema that the table or view is in.</p>
<p><b>TABLE_NAME</b>: The name of the table or view.</p>
<p><b>TABLE_TYPE</b>: The type of object returned. Will be one of &quot;TABLE&quot;, &quot;VIEW&quot;, &quot;MATERIALIZED VIEW&quot;, &quot;SYSTEM VIEW&quot;, &quot;SYSTEM MATERIALIZED VIEW&quot;, &quot;SYSTEM TABLE&quot;, &quot;FOREIGN TABLE&quot;, &quot;SYSTEM FOREIGN TABLE&quot;, or &quot;LOCAL TEMPORARY&quot;.</p>
<p>The TABLE_SCHEM and TABLE_NAME will be quoted via quote_ident().</p>
<p>Four additional fields specific to DBD::Pg are returned:</p>
<p><b>pg_schema</b>: the unquoted name of the schema</p>
<p><b>pg_table</b>: the unquoted name of the table</p>
<p><b>pg_tablespace_name</b>: the name of the tablespace the table is in</p>
<p><b>pg_tablespace_location</b>: the location of the tablespace the table is in</p>
<p>Tables that have not been assigned to a particular tablespace (or views) will return NULL (&quot;undef&quot;) for both of the above field.</p>
<p>Rows are returned alphabetically, with all tables first, and then all views.</p>
<p>Examples of use:</p>

<pre>  ## Display all tables and views in the public schema:
  $sth = $dbh-&gt;table_info('', 'public', undef, undef);
  for my $rel (@{$sth-&gt;fetchall_arrayref({})}) {
    print &quot;$rel-&gt;{TABLE_TYPE} name is $rel-&gt;{TABLE_NAME}\n&quot;;
  }
  # Display the schema of all tables named 'foo':
  $sth = $dbh-&gt;table_info('', undef, 'foo', 'TABLE');
  for my $rel (@{$sth-&gt;fetchall_arrayref({})}) {
    print &quot;Table name is $rel-&gt;{TABLE_SCHEM}.$rel-&gt;{TABLE_NAME}\n&quot;;
  }
</pre>
<p><b><i>column_info</i></b><i></i></p>

<pre>  $sth = $dbh-&gt;column_info( undef, $schema, $table, $column );
</pre>
<p>Supported by this driver as proposed by DBI with the following exceptions. These fields always return NULL (&quot;undef&quot;):</p>

<pre>   BUFFER_LENGTH
   NUM_PREC_RADIX
   SQL_DATA_TYPE
   SQL_DATETIME_SUB
   CHAR_OCTET_LENGTH
</pre>
<p>Seven additional non-standard fields are returned:</p>
<p><b>pg_type</b>: data type with additional info i.e. &quot;character varying(20)&quot;</p>
<p><b>pg_constraint</b>: shows CHECK constraints which reference the column (multiple constraints are newline separated)</p>
<p><b>pg_database</b>: the unquoted name of the database</p>
<p><b>pg_schema</b>: the unquoted name of the schema</p>
<p><b>pg_table</b>: the unquoted name of the table</p>
<p><b>pg_column</b>: the unquoted name of the column</p>
<p><b>pg_enum_values</b>: an array reference of allowed values for an enum column</p>
<p>Note that the TABLE_CAT, TABLE_SCHEM, TABLE_NAME, and COLUMN_NAME fields all return output wrapped in <b>quote_ident()</b>. If you need the unquoted version, use the pg_ fields above.</p>
<p><b><i>primary_key_info</i></b><i></i></p>

<pre>  $sth = $dbh-&gt;primary_key_info( undef, $schema, $table, \%attr );
</pre>
<p>Supported by this driver as proposed by DBI. There are no search patterns allowed, but leaving the $schema argument blank will cause the first table found in the schema search path to be used. An additional field, &quot;DATA_TYPE&quot;, is returned and shows the data type for each of the arguments in the &quot;COLUMN_NAME&quot; field.</p>
<p>This method will also return tablespace information for servers that support tablespaces. See the &quot;table_info&quot; entry for more information.</p>
<p>Five additional fields are returned:</p>
<p><b>pg_tablespace_name</b>: name of the tablespace, if any</p>
<p><b>pg_tablespace_location</b>: location of the tablespace</p>
<p><b>pg_schema</b>: the unquoted name of the schema</p>
<p><b>pg_table</b>: the unquoted name of the table</p>
<p><b>pg_column</b>: the unquoted name of the column or columns</p>
<p>In addition to the standard format of returning one row for each column found for the primary key, you can pass the &quot;pg_onerow&quot; attribute to force a single row to be used. If the primary key has multiple columns, the &quot;KEY_SEQ&quot;, &quot;COLUMN_NAME&quot;, and &quot;DATA_TYPE&quot; fields will return a comma-delimited string. If the &quot;pg_onerow&quot; attribute is set to &quot;2&quot;, the fields will be returned as an arrayref, which can be useful when multiple columns are involved:</p>

<pre>  $sth = $dbh-&gt;primary_key_info('', '', 'dbd_pg_test', {pg_onerow =&gt; 2});
  if (defined $sth) {
    my $pk = $sth-&gt;fetchall_arrayref()-&gt;[0];
    print &quot;Table $pk-&gt;[2] has a primary key on these columns:\n&quot;;
    for (my $x=0; defined $pk-&gt;[3][$x]; $x++) {
      print &quot;Column: $pk-&gt;[3][$x]  (data type: $pk-&gt;[6][$x])\n&quot;;
    }
  }
</pre>
<p><b><i>primary_key</i></b><i></i></p>

<pre>  @key_column_names = $dbh-&gt;primary_key(undef, $schema, $table);
</pre>
<p>Simple interface to the &quot;primary_key_info&quot; method. Returns a list of the column names that comprise the primary key of the specified table. The list is in primary key column sequence order. If there is no primary key then an empty list is returned.</p>
<p><b><i>foreign_key_info</i></b><i></i></p>

<pre>  $sth = $dbh-&gt;foreign_key_info( $pk_catalog, $pk_schema, $pk_table,
                                 $fk_catalog, $fk_schema, $fk_table );
</pre>
<p>Supported by this driver as proposed by DBI, using the SQL/CLI variant. There are no search patterns allowed, but leaving the $schema argument blank will cause the first table found in the schema search path to be used. Two additional fields, &quot;UK_DATA_TYPE&quot; and &quot;FK_DATA_TYPE&quot;, are returned to show the data type for the unique and foreign key columns. Foreign keys that have no named constraint (where the referenced column only has an unique index) will return &quot;undef&quot; for the &quot;UK_NAME&quot; field.</p>
<p><b><i>statistics_info</i></b><i></i></p>

<pre>  $sth = $dbh-&gt;statistics_info( undef, $schema, $table, $unique_only, $quick );
</pre>
<p>Returns a statement handle that can be fetched from to give statistics information on a specific table and its indexes. The $table argument is mandatory. The $schema argument is optional but recommended. The $unique_only argument, if true, causes only information about unique indexes to be returned. The $quick argument is not used by DBD::Pg. For information on the format of the standard rows returned, please see the DBI documentation.</p>
<p>DBI section on statistics_info</p>
<p>In addition, the following Postgres specific columns are returned:</p>
<dl> 
<dt>pg_expression</dt> 
<dd>Postgres allows indexes on functions and scalar expressions based on one or more columns. This field will always be populated if this is an index row. The lack of an entry in the COLUMN_NAME should indicate that this is an index expression.</dd> 
<dt>pg_is_key_column</dt> 
<dd>Postgres (since version 11) allows including non-key columns in indexes so they can be retrieved by index-only scans. This field will be false for such columns, and true for normal index columns.</dd> 
<dt>pg_null_ordering</dt> 
<dd>In addition to &quot;ASC&quot; and &quot;DESC&quot;, Postgres supports specifying &quot;NULLS FIRST&quot; or &quot;NULLS LAST&quot; for index columns. For columns of indexes that support ordering, this field will be &quot;first&quot; or &quot;last&quot;, otherwise it will be &quot;undef&quot;;</dd>
</dl>
<p><b><i>tables</i></b><i></i></p>

<pre>  @names = $dbh-&gt;tables( undef, $schema, $table, $type, \%attr );
</pre>
<p>Supported by this driver as proposed by DBI. This method returns all tables and/or views (including foreign tables and materialized views) which are visible to the current user: see &quot;table_info&quot; for more information about the arguments. The name of the schema appears before the table or view name. This can be turned off by adding in the &quot;pg_noprefix&quot; attribute:</p>

<pre>  my @tables = $dbh-&gt;tables( '', '', 'dbd_pg_test', '', {pg_noprefix =&gt; 1} );
</pre>
<p><b><i>type_info_all</i></b><i></i></p>

<pre>  $type_info_all = $dbh-&gt;type_info_all;
</pre>
<p>Supported by this driver as proposed by DBI. Information is only provided for SQL datatypes and for frequently used datatypes. The mapping between the PostgreSQL typename and the SQL92 datatype (if possible) has been done according to the following table:</p>

<pre>  +---------------+------------------------------------+
  | typname       | SQL92                              |
  |---------------+------------------------------------|
  | bool          | BOOL                               |
  | text          | /                                  |
  | bpchar        | CHAR(n)                            |
  | varchar       | VARCHAR(n)                         |
  | int2          | SMALLINT                           |
  | int4          | INT                                |
  | int8          | BIGINT                             |
  | money         | /                                  |
  | float4        | FLOAT(p)   p&lt;7=float4, p&lt;16=float8 |
  | float8        | REAL                               |
  | abstime       | /                                  |
  | reltime       | /                                  |
  | tinterval     | /                                  |
  | date          | /                                  |
  | time          | /                                  |
  | datetime      | /                                  |
  | timespan      | TINTERVAL                          |
  | timestamp     | TIMESTAMP                          |
  +---------------+------------------------------------+
</pre>
<p><b><i>type_info</i></b><i></i></p>

<pre>  @type_info = $dbh-&gt;type_info($data_type);
</pre>
<p>Returns a list of hash references holding information about one or more variants of $data_type. See the DBI documentation for more details.</p>
<p><b><i>pg_server_trace</i></b><i></i></p>

<pre>  $dbh-&gt;pg_server_trace($filehandle);
</pre>
<p>Writes debugging information from the PostgreSQL backend to a file. This is not related to the DBI &quot;trace&quot; method and you should not use this method unless you know what you are doing. If you do enable this, be aware that the file will grow very large, very quick. To stop logging to the file, use the &quot;pg_server_untrace&quot; method. The first argument must be a file handle, not a filename. Example:</p>

<pre>  my $pid = $dbh-&gt;{pg_pid};
  my $file = &quot;pgbackend.$pid.debug.log&quot;;
  open(my $fh, &quot;&gt;$file&quot;) or die qq{Could not open &quot;$file&quot;: $!\n};
  $dbh-&gt;pg_server_trace($fh);
  ## Run code you want to trace here
  $dbh-&gt;pg_server_untrace;
  close($fh);
</pre>
<p><b><i>pg_server_untrace</i></b><i></i></p>

<pre>  $dbh-&gt;pg_server_untrace;
</pre>
<p>Stop server logging to a previously opened file.</p>
<p><b><i>selectrow_array</i></b><i></i></p>

<pre>  @row_ary = $dbh-&gt;selectrow_array($sql);
  @row_ary = $dbh-&gt;selectrow_array($sql, \%attr);
  @row_ary = $dbh-&gt;selectrow_array($sql, \%attr, @bind_values);
</pre>
<p>Returns an array of row information after preparing and executing the provided SQL string. The rows are returned by calling &quot;fetchrow_array&quot;. The string can also be a statement handle generated by a previous prepare. Note that only the first row of data is returned. If called in a scalar context, only the first column of the first row is returned. Because this is not portable, it is not recommended that you use this method in that way.</p>
<p><b><i>selectrow_arrayref</i></b><i></i></p>

<pre>  $ary_ref = $dbh-&gt;selectrow_arrayref($statement);
  $ary_ref = $dbh-&gt;selectrow_arrayref($statement, \%attr);
  $ary_ref = $dbh-&gt;selectrow_arrayref($statement, \%attr, @bind_values);
</pre>
<p>Exactly the same as &quot;selectrow_array&quot;, except that it returns a reference to an array, by internal use of the &quot;fetchrow_arrayref&quot; method.</p>
<p><b><i>selectrow_hashref</i></b><i></i></p>

<pre>  $hash_ref = $dbh-&gt;selectrow_hashref($sql);
  $hash_ref = $dbh-&gt;selectrow_hashref($sql, \%attr);
  $hash_ref = $dbh-&gt;selectrow_hashref($sql, \%attr, @bind_values);
</pre>
<p>Exactly the same as &quot;selectrow_array&quot;, except that it returns a reference to an hash, by internal use of the &quot;fetchrow_hashref&quot; method.</p>
<p><b><i>clone</i></b><i></i></p>

<pre>  $other_dbh = $dbh-&gt;clone();
</pre>
<p>Creates a copy of the database handle by connecting with the same parameters as the original handle, then trying to merge the attributes. See the DBI documentation for complete usage.</p>
<p><b><i>pg_continue_connect</i></b><i></i></p>

<pre>  $rc = $dbh-&gt;pg_continue_connect();
</pre>
<p>Continues an asynchronous connect operation. See <b>Asynchronous</b> <b>Connect</b> below. After an asynchronous connect was initiated, this method must be called in a loop for as long as it returns either 1 or 2, indicating a desire to read or write data, respectively. Afterwards, the next call to pg_continue_connect must not take place until an indication that data can either be read or written on the current pg_socket was obtained (e.g. via select).</p>
<p>The method returns -1 if no asynchronous connect was in progress, -2 to indicate that an asynchronous connect failed and 0 if the connection was successfully established.</p>
<p>The socket may have changed after each call to the method.</p> <h3>Database Handle Attributes</h3>
<p><b><i>AutoCommit</i></b><i> (boolean)</i></p>
<p>Supported by DBD::Pg as proposed by DBI. According to the classification of DBI, PostgreSQL is a database in which a transaction must be explicitly started. Without starting a transaction, every change to the database becomes immediately permanent. The default of AutoCommit is on, but this may change in the future, so it is highly recommended that you explicitly set it when calling &quot;connect&quot;. For details see the notes about &quot;Transactions&quot; elsewhere in this document.</p>
<p><b><i>ParamValues</i></b><i> (hash ref, read-only)</i></p>
<p>Ignored unless inside a &quot;do&quot; method call. There it is temporarily aliased to the &quot;ParamValues&quot; hash from the temporary statement handle inside an internal &quot;prepare / execute / fetch&quot; routine, invisible from outside, and is treated correspondingly (see &quot;ParamValues&quot; in &quot;Statement Handle Attributes&quot;). This allows for correct reporting of values bound to placeholders to the caller, should the query fail (see &quot;ShowErrorStatement&quot;).</p>
<p><b><i>pg_bool_tf</i></b><i> (boolean)</i></p>
<p>DBD::Pg specific attribute. If true, boolean values will be returned as the characters 't' and 'f' instead of '1' and '0'. On Perl 5.36 and newer, distinguished boolean values (see &quot;is_bool&quot; in builtin) will also be sent as 't' and 'f' when used as placeholder values.</p>
<p><b><i>ReadOnly</i></b><i> (boolean)</i></p>
<p>$dbh-&gt;{ReadOnly} = 1;</p>
<p>Specifies if the current database connection should be in read-only mode or not. In this mode, changes that change the database are not allowed and will throw an error. Note: this method will <b>not</b> work if &quot;AutoCommit&quot; is true. The read-only effect is accomplished by sending a SET TRANSACTION READ ONLY after every begin. For more details, please see:</p>
<p>http://www.postgresql.org/docs/current/interactive/sql-set-transaction.html</p>
<p>Please not that this method is not foolproof: there are still ways to update the database. Consider this a safety net to catch applications that should not be issuing commands such as INSERT, UPDATE, or DELETE.</p>
<p>This method requires DBI version 1.55 or better.</p>
<p><b><i>pg_server_prepare</i></b><i> (boolean)</i></p>
<p>DBD::Pg specific attribute. Indicates if DBD::Pg should attempt to use server-side prepared statements. The default value, true, indicates that prepared statements should be used whenever possible. See the section on the &quot;prepare&quot; method for more information.</p>
<p><b><i>pg_switch_prepared</i></b><i> (integer)</i></p>
<p>DBD::Pg specific attribute. Indicates when DBD::Pg will internally switch from using PQexecParams to PQexecPrepared. In other words, when it will start using server-side prepared statements (assuming all other requirements for them are met). The default value, 2, means that a prepared statement will be prepared and used the second and subsequent time execute is called. To always use PQexecPrepared instead of PQexecParams, set pg_switch_prepared to 1 (this was the default behavior in earlier versions). Setting pg_switch_prepared to 0 will force DBD::Pg to always use PQexecParams.</p>
<p><b><i>pg_placeholder_dollaronly</i></b><i> (boolean)</i></p>
<p>DBD::Pg specific attribute. Defaults to false. When true, question marks inside of statements are not treated as placeholders. Useful for statements that contain unquoted question marks, such as geometric operators. Note that you may also simply escape question marks with a backslash to prevent them from being treated as placeholders.</p>
<p><b><i>pg_placeholder_nocolons</i></b><i> (boolean)</i></p>
<p>DBD::Pg specific attribute. Defaults to false. When true, colons inside of statements are not treated as placeholders. Useful for statements that contain an array slice. You may also place a backslash directly before the colon to prevent it from being treated as a placeholder.</p>
<p><b><i>pg_enable_utf8</i></b><i> (integer)</i></p>
<p>DBD::Pg specific attribute. The behavior of DBD::Pg with regards to this flag has changed as of version 3.0.0. The default value for this attribute, -1, tells DBD::Pg to UTF8-decode all strings coming back from the database if the client_encoding is set to &quot;UTF8&quot;. Use of this default is highly encouraged. If your code was previously using pg_enable_utf8, you can probably remove mention of it entirely.</p>
<p>If this attribute is set to 0, then DBD::Pg will <b>never</b> UTF8-decode returned data, regardless of the current client_encoding.</p>
<p>If this attribute is set to 1, then DBD::Pg will <b>always</b> UTF8-decode returned data, regardless of the current client_encoding (with the exception of bytea data).</p>
<p>Note that the value of client_encoding is only checked on connection time. If you change the client_encoding to/from 'UTF8' after connecting, you can set pg_enable_utf8 to -1 to force DBD::Pg to read in the new client_encoding and act accordingly.</p>
<p><b><i>pg_int8_as_string</i></b><i> (integer)</i></p>
<p>DBD::Pg specific attribute. Since version 3.0.0 the processing of SQL_INT8 has changed, before that 64 bit values were returned as strings, starting from version 3.0.0 64 bit values are returned as numbers. This flag makes it possible to return the old behavior. The old behavior is useful when encoding the results of a call in JSON format and passing it to JavaScript for processing, where integer values have a precision of no more than 53 bits.</p>
<p><b><i>pg_skip_deallocate</i></b><i> (integer)</i></p>
<p>DBD::Pg specific attribute. By default this is false, and causes prepared statements created by us to be deallocated when no longer needed (i.e. when the handle is destroyed). By setting this to true, this deallocation is skipped entirely. This is useful when there is something else taking over responsibility for prepared statements.</p>
<p><b><i>pg_errorlevel</i></b><i> (integer)</i></p>
<p>DBD::Pg specific attribute. Sets the amount of information returned by the server's error messages. Valid entries are 0, 1, and 2. Any other number will be forced to the default value of 1.</p>
<p>A value of 0 (&quot;TERSE&quot;) will show severity, primary text, and position only and will usually fit on a single line. A value of 1 (&quot;DEFAULT&quot;) will also show any detail, hint, or context fields. A value of 2 (&quot;VERBOSE&quot;) will show all available information.</p>
<p><b><i>pg_lib_version</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. Indicates which version of PostgreSQL that DBD::Pg was compiled against. In other words, which libraries were used. Returns a number with major, minor, and revision together; version 8.1.4 would be returned as 80104.</p>
<p><b><i>pg_server_version</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. Indicates which version of PostgreSQL that the current database handle is connected to. Returns a number with major, minor, and revision together; version 8.0.1 would be 80001.</p>
<p><b><i>Name</i></b><i> (string, read-only)</i></p>
<p>Returns the name of the current database. This is the same as the DSN, without the &quot;dbi:Pg:&quot; part. Before version 2.0.0, this only returned the bare database name (e.g. 'foo'). From version 2.0.0 onwards, it returns the more correct output (e.g. 'dbname=foo')</p>
<p><b><i>Username</i></b><i> (string, read-only)</i></p>
<p>Returns the name of the user connected to the database.</p>
<p><b><i>pg_db</i></b><i> (string, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the name of the current database.</p>
<p><b><i>pg_user</i></b><i> (string, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the name of the user that connected to the server.</p>
<p><b><i>pg_host</i></b><i> (string, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the host of the current server connection. Locally connected hosts will return an empty string.</p>
<p><b><i>pg_port</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the port of the connection to the server.</p>
<p><b><i>pg_socket</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the file description number of the connection socket to the server.</p>
<p><b><i>pg_pass</i></b><i> (string, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the password used to connect to the server.</p>
<p><b><i>pg_options</i></b><i> (string, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the command-line options passed to the server. May be an empty string.</p>
<p><b><i>pg_default_port</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the default port used if none is specifically given.</p>
<p><b><i>pg_pid</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the process id (PID) of the backend server process handling the connection.</p>
<p><b><i>pg_prepare_now</i></b><i> (boolean)</i></p>
<p>DBD::Pg specific attribute. Default is off. If true, then the &quot;prepare&quot; method will immediately prepare commands, rather than waiting until the first execute.</p>
<p><b><i>pg_expand_array</i></b><i> (boolean)</i></p>
<p>DBD::Pg specific attribute. Defaults to true. If false, arrays returned from the server will not be changed into a Perl arrayref, but remain as a string.</p>
<p><b><i>pg_async_status</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the current status of an asynchronous command. 0 indicates no asynchronous command is in progress, 1 indicates that an asynchronous command has started and -1 indicated that an asynchronous command has been cancelled.</p>
<p><b><i>pg_standard_conforming_strings</i></b><i> (boolean, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns true if the server is currently using standard conforming strings. Only available if the target server is version 8.2 or better.</p>
<p><b><i>pg_INV_READ</i></b><i> (integer, read-only)</i></p>
<p>Constant to be used for the mode in &quot;pg_lo_creat&quot; and &quot;pg_lo_open&quot;.</p>
<p><b><i>pg_INV_WRITE</i></b><i> (integer, read-only)</i></p>
<p>Constant to be used for the mode in &quot;pg_lo_creat&quot; and &quot;pg_lo_open&quot;.</p>
<p><b><i>Driver</i></b><i> (handle, read-only)</i></p>
<p>Holds the handle of the parent driver. The only recommended use for this is to find the name of the driver using:</p>

<pre>  $dbh-&gt;{Driver}-&gt;{Name}
</pre>
<p><b><i>pg_protocol</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the version of the PostgreSQL server. If DBD::Pg is unable to figure out the version, it will return a &quot;0&quot;. Otherwise, a &quot;3&quot; is returned.</p>
<p><b><i>RowCacheSize</i></b><i></i></p>
<p>Not used by DBD::Pg</p> <h2>DBI STATEMENT HANDLE OBJECTS</h2> <h3>Statement Handle Methods</h3>
<p><b><i>bind_param</i></b><i></i></p>

<pre>  $rv = $sth-&gt;bind_param($param_num, $bind_value);
  $rv = $sth-&gt;bind_param($param_num, $bind_value, $bind_type);
  $rv = $sth-&gt;bind_param($param_num, $bind_value, \%attr);
</pre>
<p>Allows the user to bind a value and/or a data type to a placeholder. This is especially important when using server-side prepares. See the &quot;prepare&quot; method for more information.</p>
<p>The value of $param_num is a number if using the '?' or '$1' style placeholders. If using &quot;:foo&quot; style placeholders, the complete name (e.g. &quot;:foo&quot;) must be given. For numeric values, you can either use a number or use a literal '$1'. See the examples below.</p>
<p>The $bind_value argument is fairly self-explanatory. A value of &quot;undef&quot; will bind a &quot;NULL&quot; to the placeholder. Using &quot;undef&quot; is useful when you want to change just the type and will be overwriting the value later. (Any value is actually usable, but &quot;undef&quot; is easy and efficient).</p>
<p>The &quot;\%attr&quot; hash is used to indicate the data type of the placeholder. The default value is &quot;varchar&quot;. If you need something else, you must use one of the values provided by DBI or by DBD::Pg. To use a SQL value, modify your &quot;use DBI&quot; statement at the top of your script as follows:</p>

<pre>  use DBI qw(:sql_types);
</pre>
<p>This will import some constants into your script. You can plug those directly into the &quot;bind_param&quot; call. Some common ones that you will encounter are:</p>

<pre>  SQL_INTEGER
</pre>
<p>To use PostgreSQL data types, import the list of values like this:</p>

<pre>  use DBD::Pg qw(:pg_types);
</pre>
<p>You can then set the data types by setting the value of the &quot;pg_type&quot; key in the hash passed to &quot;bind_param&quot;. The current list of Postgres data types exported is:</p>

<pre> PG_ACLITEM PG_ACLITEMARRAY PG_ANY PG_ANYARRAY PG_ANYCOMPATIBLE PG_ANYCOMPATIBLEARRAY
 PG_ANYCOMPATIBLEMULTIRANGE PG_ANYCOMPATIBLENONARRAY PG_ANYCOMPATIBLERANGE PG_ANYELEMENT PG_ANYENUM PG_ANYMULTIRANGE
 PG_ANYNONARRAY PG_ANYRANGE PG_BIT PG_BITARRAY PG_BOOL PG_BOOLARRAY
 PG_BOX PG_BOXARRAY PG_BPCHAR PG_BPCHARARRAY PG_BYTEA PG_BYTEAARRAY
 PG_CHAR PG_CHARARRAY PG_CID PG_CIDARRAY PG_CIDR PG_CIDRARRAY
 PG_CIRCLE PG_CIRCLEARRAY PG_CSTRING PG_CSTRINGARRAY PG_DATE PG_DATEARRAY
 PG_DATEMULTIRANGE PG_DATEMULTIRANGEARRAY PG_DATERANGE PG_DATERANGEARRAY PG_EVENT_TRIGGER PG_FDW_HANDLER
 PG_FLOAT4 PG_FLOAT4ARRAY PG_FLOAT8 PG_FLOAT8ARRAY PG_GTSVECTOR PG_GTSVECTORARRAY
 PG_INDEX_AM_HANDLER PG_INET PG_INETARRAY PG_INT2 PG_INT2ARRAY PG_INT2VECTOR
 PG_INT2VECTORARRAY PG_INT4 PG_INT4ARRAY PG_INT4MULTIRANGE PG_INT4MULTIRANGEARRAY PG_INT4RANGE
 PG_INT4RANGEARRAY PG_INT8 PG_INT8ARRAY PG_INT8MULTIRANGE PG_INT8MULTIRANGEARRAY PG_INT8RANGE
 PG_INT8RANGEARRAY PG_INTERNAL PG_INTERVAL PG_INTERVALARRAY PG_JSON PG_JSONARRAY
 PG_JSONB PG_JSONBARRAY PG_JSONPATH PG_JSONPATHARRAY PG_LANGUAGE_HANDLER PG_LINE
 PG_LINEARRAY PG_LSEG PG_LSEGARRAY PG_MACADDR PG_MACADDR8 PG_MACADDR8ARRAY
 PG_MACADDRARRAY PG_MONEY PG_MONEYARRAY PG_NAME PG_NAMEARRAY PG_NUMERIC
 PG_NUMERICARRAY PG_NUMMULTIRANGE PG_NUMMULTIRANGEARRAY PG_NUMRANGE PG_NUMRANGEARRAY PG_OID
 PG_OID8 PG_OID8ARRAY PG_OIDARRAY PG_OIDVECTOR PG_OIDVECTORARRAY PG_PATH
 PG_PATHARRAY PG_PG_ATTRIBUTE PG_PG_ATTRIBUTEARRAY PG_PG_BRIN_BLOOM_SUMMARY PG_PG_BRIN_MINMAX_MULTI_SUMMARY PG_PG_CLASS
 PG_PG_CLASSARRAY PG_PG_DDL_COMMAND PG_PG_DEPENDENCIES PG_PG_LSN PG_PG_LSNARRAY PG_PG_MCV_LIST
 PG_PG_NDISTINCT PG_PG_NODE_TREE PG_PG_PROC PG_PG_PROCARRAY PG_PG_SNAPSHOT PG_PG_SNAPSHOTARRAY
 PG_PG_TYPE PG_PG_TYPEARRAY PG_POINT PG_POINTARRAY PG_POLYGON PG_POLYGONARRAY
 PG_RECORD PG_RECORDARRAY PG_REFCURSOR PG_REFCURSORARRAY PG_REGCLASS PG_REGCLASSARRAY
 PG_REGCOLLATION PG_REGCOLLATIONARRAY PG_REGCONFIG PG_REGCONFIGARRAY PG_REGDATABASE PG_REGDATABASEARRAY
 PG_REGDICTIONARY PG_REGDICTIONARYARRAY PG_REGNAMESPACE PG_REGNAMESPACEARRAY PG_REGOPER PG_REGOPERARRAY
 PG_REGOPERATOR PG_REGOPERATORARRAY PG_REGPROC PG_REGPROCARRAY PG_REGPROCEDURE PG_REGPROCEDUREARRAY
 PG_REGROLE PG_REGROLEARRAY PG_REGTYPE PG_REGTYPEARRAY PG_TABLE_AM_HANDLER PG_TEXT
 PG_TEXTARRAY PG_TID PG_TIDARRAY PG_TIME PG_TIMEARRAY PG_TIMESTAMP
 PG_TIMESTAMPARRAY PG_TIMESTAMPTZ PG_TIMESTAMPTZARRAY PG_TIMETZ PG_TIMETZARRAY PG_TRIGGER
 PG_TSMULTIRANGE PG_TSMULTIRANGEARRAY PG_TSM_HANDLER PG_TSQUERY PG_TSQUERYARRAY PG_TSRANGE
 PG_TSRANGEARRAY PG_TSTZMULTIRANGE PG_TSTZMULTIRANGEARRAY PG_TSTZRANGE PG_TSTZRANGEARRAY PG_TSVECTOR
 PG_TSVECTORARRAY PG_TXID_SNAPSHOT PG_TXID_SNAPSHOTARRAY PG_UNKNOWN PG_UUID PG_UUIDARRAY
 PG_VARBIT PG_VARBITARRAY PG_VARCHAR PG_VARCHARARRAY PG_VOID PG_XID
 PG_XID8 PG_XID8ARRAY PG_XIDARRAY PG_XML PG_XMLARRAY
</pre>
<p>Be warned that PG_CHAR is probably not what you think it is. When in doubt, use PG_TEXT for anything storing a non-numeric string.</p>
<p>Data types are &quot;sticky,&quot; in that once a data type is set to a certain placeholder, it will remain for that placeholder, unless it is explicitly set to something else afterwards. If the statement has already been prepared, and you switch the data type to something else, DBD::Pg will re-prepare the statement for you before doing the next execute.</p>
<p>Examples:</p>

<pre>  use DBI qw(:sql_types);
  use DBD::Pg qw(:pg_types);
  $SQL = &quot;SELECT id FROM ptable WHERE size &gt; ? AND title = ?&quot;;
  $sth = $dbh-&gt;prepare($SQL);
  ## Both arguments below are bound to placeholders as &quot;varchar&quot;
  $sth-&gt;execute(123, &quot;Merk&quot;);
  ## Reset the datatype for the first placeholder to an integer
  $sth-&gt;bind_param(1, undef, SQL_INTEGER);
  ## The &quot;undef&quot; bound above is not used, since we supply params to execute
  $sth-&gt;execute(123, &quot;Merk&quot;);
  ## Set the first placeholder's value and data type
  $sth-&gt;bind_param(1, 234, { pg_type =&gt; PG_TIMESTAMP });
  ## Set the second placeholder's value and data type.
  ## We don't send a third argument, so the default &quot;varchar&quot; is used
  $sth-&gt;bind_param('$2', &quot;Zool&quot;);
  ## We realize that the wrong data type was set above, so we change it:
  $sth-&gt;bind_param('$1', 234, { pg_type =&gt; SQL_INTEGER });
  ## We also got the wrong value, so we change that as well.
  ## Because the data type is sticky, we don't need to change it
  $sth-&gt;bind_param(1, 567);
  ## This executes the statement with 567 (integer) and &quot;Zool&quot; (varchar)
  $sth-&gt;execute();
</pre>
<p><b><i>bind_param_inout</i></b><i></i></p>

<pre>  $rv = $sth-&gt;bind_param_inout($param_num, \$scalar, 0);
</pre>
<p>Experimental support for this feature is provided. The first argument to bind_param_inout should be a placeholder number. The second argument should be a reference to a scalar variable in your script. The third argument is not used and should simply be set to 0. Note that what this really does is assign a returned column to the variable, in the order in which the column appears. For example:</p>

<pre>  my $foo = 123;
  $sth = $dbh-&gt;prepare(&quot;SELECT 1+?::int&quot;);
  $sth-&gt;bind_param_inout(1, \$foo, 0);
  $foo = 222;
  $sth-&gt;execute(444);
  $sth-&gt;fetch;
</pre>
<p>The above will cause $foo to have a new value of &quot;223&quot; after the final fetch. Note that the variables bound in this manner are very sticky, and will trump any values passed in to execute. This is because the binding is done as late as possible, at the <b>execute()</b> stage, allowing the value to be changed between the time it was bound and the time the query is executed. Thus, the above execute is the same as:</p>

<pre>  $sth-&gt;execute();
</pre>
<p><b><i>bind_param_array</i></b><i></i></p>

<pre>  $rv = $sth-&gt;bind_param_array($param_num, $array_ref_or_value)
  $rv = $sth-&gt;bind_param_array($param_num, $array_ref_or_value, $bind_type)
  $rv = $sth-&gt;bind_param_array($param_num, $array_ref_or_value, \%attr)
</pre>
<p>Binds an array of values to a placeholder, so that each is used in turn by a call to the &quot;execute_array&quot; method.</p>
<p><b><i>execute</i></b><i></i></p>

<pre>  $rv = $sth-&gt;execute(@bind_values);
</pre>
<p>Executes a previously prepared statement. In addition to &quot;UPDATE&quot;, &quot;DELETE&quot;, &quot;INSERT&quot; statements, for which it returns always the number of affected rows, the &quot;execute&quot; method can also be used for &quot;SELECT ... INTO table&quot; statements.</p>
<p>The &quot;prepare/bind/execute&quot; process has changed significantly for PostgreSQL servers 7.4 and later: please see the prepare() and bind_param() entries for much more information.</p>
<p>Setting one of the bind_values to &quot;undef&quot; is the equivalent of setting the value to NULL in the database. Setting the bind_value to $DBDPG_DEFAULT is equivalent to sending the literal string 'DEFAULT' to the backend. Note that using this option will force server-side prepares off until such time as PostgreSQL supports using DEFAULT in prepared statements.</p>
<p>DBD::Pg also supports passing in arrays to execute: simply pass in an arrayref, and DBD::Pg will flatten it into a string suitable for input on the backend.</p>
<p>If you are using Postgres version 8.2 or greater, you can also use any of the fetch methods to retrieve the values of a &quot;RETURNING&quot; clause after you execute an &quot;UPDATE&quot;, &quot;DELETE&quot;, or &quot;INSERT&quot;. For example:</p>

<pre>  $dbh-&gt;do(q{CREATE TABLE abc (id SERIAL, country TEXT)});
  $SQL = q{INSERT INTO abc (country) VALUES (?) RETURNING id};
  $sth = $dbh-&gt;prepare($SQL);
  $sth-&gt;execute('France');
  $countryid = $sth-&gt;fetch()-&gt;[0];
  $sth-&gt;execute('New Zealand');
  $countryid = $sth-&gt;fetch()-&gt;[0];
</pre>
<p><b><i>execute_array</i></b><i></i></p>

<pre>  $tuples = $sth-&gt;execute_array() or die $sth-&gt;errstr;
  $tuples = $sth-&gt;execute_array(\%attr) or die $sth-&gt;errstr;
  $tuples = $sth-&gt;execute_array(\%attr, @bind_values) or die $sth-&gt;errstr;
  ($tuples, $rows) = $sth-&gt;execute_array(\%attr) or die $sth-&gt;errstr;
  ($tuples, $rows) = $sth-&gt;execute_array(\%attr, @bind_values) or die $sth-&gt;errstr;
</pre>
<p>Execute a prepared statement once for each item in a passed-in hashref, or items that were previously bound via the &quot;bind_param_array&quot; method. See the DBI documentation for more details.</p>
<p><b><i>execute_for_fetch</i></b><i></i></p>

<pre>  $tuples = $sth-&gt;execute_for_fetch($fetch_tuple_sub);
  $tuples = $sth-&gt;execute_for_fetch($fetch_tuple_sub, \@tuple_status);
  ($tuples, $rows) = $sth-&gt;execute_for_fetch($fetch_tuple_sub);
  ($tuples, $rows) = $sth-&gt;execute_for_fetch($fetch_tuple_sub, \@tuple_status);
</pre>
<p>Used internally by the &quot;execute_array&quot; method, and rarely used directly. See the DBI documentation for more details.</p>
<p><b><i>fetchrow_arrayref</i></b><i></i></p>

<pre>  $ary_ref = $sth-&gt;fetchrow_arrayref;
</pre>
<p>Fetches the next row of data from the statement handle, and returns a reference to an array holding the column values. Any columns that are NULL are returned as undef within the array.</p>
<p>If there are no more rows or if an error occurs, then this method returns undef. You should check &quot;$sth-&gt;err&quot; afterwards (or use the RaiseError attribute) to discover if the undef returned was due to an error.</p>
<p>Note that the same array reference is returned for each fetch, so don't store the reference and then use it after a later fetch. Also, the elements of the array are also reused for each row, so take care if you want to take a reference to an element. See also &quot;bind_columns&quot;.</p>
<p><b><i>fetchrow_array</i></b><i></i></p>

<pre>  @ary = $sth-&gt;fetchrow_array;
</pre>
<p>Similar to the &quot;fetchrow_arrayref&quot; method, but returns a list of column information rather than a reference to a list. Do not use this in a scalar context.</p>
<p><b><i>fetchrow_hashref</i></b><i></i></p>

<pre>  $hash_ref = $sth-&gt;fetchrow_hashref;
  $hash_ref = $sth-&gt;fetchrow_hashref($name);
</pre>
<p>Fetches the next row of data and returns a hashref containing the name of the columns as the keys and the data itself as the values. Any NULL value is returned as an undef value.</p>
<p>If there are no more rows or if an error occurs, then this method returns undef. You should check &quot;$sth-&gt;err&quot; afterwards (or use the RaiseError attribute) to discover if the undef returned was due to an error.</p>
<p>The optional $name argument should be either &quot;NAME&quot;, &quot;NAME_lc&quot; or &quot;NAME_uc&quot;, and indicates what sort of transformation to make to the keys in the hash.</p>
<p><b><i>fetchall_arrayref</i></b><i></i></p>

<pre>  $tbl_ary_ref = $sth-&gt;fetchall_arrayref();
  $tbl_ary_ref = $sth-&gt;fetchall_arrayref( $slice );
  $tbl_ary_ref = $sth-&gt;fetchall_arrayref( $slice, $max_rows );
</pre>
<p>Returns a reference to an array of arrays that contains all the remaining rows to be fetched from the statement handle. If there are no more rows, an empty arrayref will be returned. If an error occurs, the data read in so far will be returned. Because of this, you should always check &quot;$sth-&gt;err&quot; after calling this method, unless RaiseError has been enabled.</p>
<p>If $slice is an array reference, fetchall_arrayref uses the &quot;fetchrow_arrayref&quot; method to fetch each row as an array ref. If the $slice array is not empty then it is used as a slice to select individual columns by perl array index number (starting at 0, unlike column and parameter numbers which start at 1).</p>
<p>With no parameters, or if $slice is undefined, fetchall_arrayref acts as if passed an empty array ref.</p>
<p>If $slice is a hash reference, fetchall_arrayref uses &quot;fetchrow_hashref&quot; to fetch each row as a hash reference.</p>
<p>See the DBI documentation for a complete discussion.</p>
<p><b><i>fetchall_hashref</i></b><i></i></p>

<pre>  $hash_ref = $sth-&gt;fetchall_hashref( $key_field );
</pre>
<p>Returns a hashref containing all rows to be fetched from the statement handle. See the DBI documentation for a full discussion.</p>
<p><b><i>finish</i></b><i></i></p>

<pre>  $rv = $sth-&gt;finish;
</pre>
<p>Indicates to DBI that you are finished with the statement handle and are not going to use it again. Only needed when you have not fetched all the possible rows.</p>
<p><b><i>rows</i></b><i></i></p>

<pre>  $rv = $sth-&gt;rows;
</pre>
<p>Returns the number of rows returned by the last query. In contrast to many other DBD modules, the number of rows is available immediately after calling &quot;$sth-&gt;execute&quot;. Note that the &quot;execute&quot; method itself returns the number of rows itself, which means that this method is rarely needed.</p>
<p><b><i>bind_col</i></b><i></i></p>

<pre>  $rv = $sth-&gt;bind_col($column_number, \$var_to_bind);
  $rv = $sth-&gt;bind_col($column_number, \$var_to_bind, \%attr );
  $rv = $sth-&gt;bind_col($column_number, \$var_to_bind, $bind_type );
</pre>
<p>Binds a Perl variable and/or some attributes to an output column of a SELECT statement. Column numbers count up from 1. You do not need to bind output columns in order to fetch data.</p>
<p>See the DBI documentation for a discussion of the optional parameters &quot;\%attr&quot; and $bind_type</p>
<p><b><i>bind_columns</i></b><i></i></p>

<pre>  $rv = $sth-&gt;bind_columns(@list_of_refs_to_vars_to_bind);
</pre>
<p>Calls the &quot;bind_col&quot; method for each column in the SELECT statement, using the supplied list.</p>
<p><b><i>dump_results</i></b><i></i></p>

<pre>  $rows = $sth-&gt;dump_results($maxlen, $lsep, $fsep, $fh);
</pre>
<p>Fetches all the rows from the statement handle, calls &quot;DBI::neat_list&quot; for each row, and prints the results to $fh (which defaults to <i>STDOUT</i>). Rows are separated by $lsep (which defaults to a newline). Columns are separated by $fsep (which defaults to a comma). The $maxlen controls how wide the output can be, and defaults to 35.</p>
<p>This method is designed as a handy utility for prototyping and testing queries. Since it uses &quot;neat_list&quot; to format and edit the string for reading by humans, it is not recommended for data transfer applications.</p>
<p><b><i>blob_read</i></b><i></i></p>

<pre>  $blob = $sth-&gt;blob_read($id, $offset, $len);
</pre>
<p>Supported by DBD::Pg. This method is implemented by DBI but not currently documented by DBI, so this method might change.</p>
<p>This method seems to be heavily influenced by the current implementation of blobs in Oracle. Nevertheless we try to be as compatible as possible. Whereas Oracle suffers from the limitation that blobs are related to tables and every table can have only one blob (datatype LONG), PostgreSQL handles its blobs independent of any table by using so-called object identifiers. This explains why the &quot;blob_read&quot; method is blessed into the STATEMENT package and not part of the DATABASE package. Here the field parameter has been used to handle this object identifier. The offset and len parameters may be set to zero, in which case the whole blob is fetched at once.</p>
<p>See also the PostgreSQL-specific functions concerning blobs, which are available via the &quot;func&quot; interface.</p>
<p>For further information and examples about blobs, please read the chapter about Large Objects in the PostgreSQL Programmer's Guide at &lt;http://www.postgresql.org/docs/current/static/largeobjects.html&gt;.</p>
<p><b><i>pg_canonical_ids</i></b><i></i></p>

<pre>  $data = $sth-&gt;pg_canonical_ids;
</pre>
<p>DBD::Pg specific method. It returns Oid of table and position in table for every column in result set.</p>
<p>Returns array of arrays with <i>Table Oid</i> and <i>Column Position</i> for every column in result set or undef if current column is not a simple reference.</p>
<p><b><i>pg_canonical_names</i></b><i></i></p>

<pre>  $data = $sth-&gt;pg_canonical_names;
</pre>
<p>DBD::Pg specific method. It returns array of original (or canonical) names (from where this data is actually came from) of columns in <i>Schema</i>.<i>Table</i>.<i>Column</i> format or undef if current column is not a simple reference.</p>
<p>Note that this method is quite slow because it need additional information from server for every column that is simple reference. Consider to use &quot;pg_canonical_ids&quot; instead.</p>
<p><b><i>last_insert_id</i></b><i></i></p>

<pre>  $rv = $sth-&gt;last_insert_id(undef, $schema, $table, undef);
  $rv = $sth-&gt;last_insert_id(undef, $schema, $table, undef, {sequence =&gt; $seqname});
</pre>
<p>This is simply an alternative way to return the same information as &quot;$dbh-&gt;last_insert_id&quot;.</p> <h3>Statement Handle Attributes</h3>
<p><b><i>NUM_OF_FIELDS</i></b><i> (integer, read-only)</i></p>
<p>Returns the number of columns returned by the current statement. A number will only be returned for SELECT statements, for SHOW statements (which always return 1), and for INSERT, UPDATE, and DELETE statements which contain a RETURNING clause. This method returns undef if called before execute().</p>
<p><b><i>NUM_OF_PARAMS</i></b><i> (integer, read-only)</i></p>
<p>Returns the number of placeholders in the current statement.</p>
<p><b><i>NAME</i></b><i> (arrayref, read-only)</i></p>
<p>Returns an arrayref of column names for the current statement. This method will only work for SELECT statements, for SHOW statements, and for INSERT, UPDATE, and DELETE statements which contain a RETURNING clause. This method returns undef if called before execute().</p>
<p><b><i>NAME_lc</i></b><i> (arrayref, read-only)</i></p>
<p>The same as the &quot;NAME&quot; attribute, except that all column names are forced to lower case.</p>
<p><b><i>NAME_uc</i></b><i> (arrayref, read-only)</i></p>
<p>The same as the &quot;NAME&quot; attribute, except that all column names are forced to upper case.</p>
<p><b><i>NAME_hash</i></b><i> (hashref, read-only)</i></p>
<p>Similar to the &quot;NAME&quot; attribute, but returns a hashref of column names instead of an arrayref. The names of the columns are the keys of the hash, and the values represent the order in which the columns are returned, starting at 0. This method returns undef if called before execute().</p>
<p><b><i>NAME_lc_hash</i></b><i> (hashref, read-only)</i></p>
<p>The same as the &quot;NAME_hash&quot; attribute, except that all column names are forced to lower case.</p>
<p><b><i>NAME_uc_hash</i></b><i> (hashref, read-only)</i></p>
<p>The same as the &quot;NAME_hash&quot; attribute, except that all column names are forced to lower case.</p>
<p><b><i>TYPE</i></b><i> (arrayref, read-only)</i></p>
<p>Returns an arrayref indicating the data type for each column in the statement. This method returns undef if called before execute().</p>
<p><b><i>PRECISION</i></b><i> (arrayref, read-only)</i></p>
<p>Returns an arrayref of integer values for each column returned by the statement. The number indicates the precision for &quot;NUMERIC&quot; columns, the size in number of characters for &quot;CHAR&quot; and &quot;VARCHAR&quot; columns, and for all other types of columns it returns the number of <i>bytes</i>. This method returns undef if called before execute().</p>
<p><b><i>SCALE</i></b><i> (arrayref, read-only)</i></p>
<p>Returns an arrayref of integer values for each column returned by the statement. The number indicates the scale of the that column. The only type that will return a value is &quot;NUMERIC&quot;. This method returns undef if called before execute().</p>
<p><b><i>NULLABLE</i></b><i> (arrayref, read-only)</i></p>
<p>Returns an arrayref of integer values for each column returned by the statement. The number indicates if the column is nullable or not. 0 = not nullable, 1 = nullable, 2 = unknown. This method returns undef if called before execute().</p>
<p><b><i>Database</i></b><i> (dbh, read-only)</i></p>
<p>Returns the database handle this statement handle was created from.</p>
<p><b><i>ParamValues</i></b><i> (hash ref, read-only)</i></p>
<p>Returns a reference to a hash containing the values currently bound to placeholders. If the &quot;named parameters&quot; type of placeholders are being used (such as &quot;:foo&quot;), then the keys of the hash will be the names of the placeholders (without the colon). If the &quot;dollar sign numbers&quot; type of placeholders are being used, the keys of the hash will be the numbers, without the dollar signs. If the &quot;question mark&quot; type is used, integer numbers will be returned, starting at one and increasing for every placeholder.</p>
<p>If this method is called before &quot;execute&quot;, the literal values passed in are returned. If called after &quot;execute&quot;, then the quoted versions of the values are returned.</p>
<p><b><i>ParamTypes</i></b><i> (hash ref, read-only)</i></p>
<p>Returns a reference to a hash containing the type names currently bound to placeholders. The keys are the same as returned by the ParamValues method. The values are hashrefs containing a single key value pair, in which the key is either 'TYPE' if the type has a generic SQL equivalent, and 'pg_type' if the type can only be expressed by a Postgres type. The value is the internal number corresponding to the type originally passed in. (Placeholders that have not yet been bound will return undef as the value). This allows the output of ParamTypes to be passed back to the &quot;bind_param&quot; method.</p>
<p><b><i>Statement</i></b><i> (string, read-only)</i></p>
<p>Returns the statement string passed to the most recent &quot;prepare&quot; method called in this database handle, even if that method failed. This is especially useful where &quot;RaiseError&quot; is enabled and the exception handler checks $@ and sees that a &quot;prepare&quot; method call failed.</p>
<p><b><i>pg_current_row</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the number of the tuple (row) that was most recently fetched. Returns zero before and after fetching is performed.</p>
<p><b><i>pg_numbound</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the number of placeholders that are currently bound (via bind_param).</p>
<p><b><i>pg_bound</i></b><i> (hashref, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns a hash of all named placeholders. The key is the name of the placeholder, and the value is a 0 or a 1, indicating if the placeholder has been bound yet (e.g. via bind_param)</p>
<p><b><i>pg_size</i></b><i> (arrayref, read-only)</i></p>
<p>DBD::Pg specific attribute. It returns a reference to an array of integer values for each column. The integer shows the size of the column in bytes. Variable length columns are indicated by -1.</p>
<p><b><i>pg_type</i></b><i> (arrayref, read-only)</i></p>
<p>DBD::Pg specific attribute. It returns a reference to an array of strings for each column. The string shows the name of the data_type.</p>
<p><b><i>pg_segments</i></b><i> (arrayref, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns an arrayref of the query split on the placeholders.</p>
<p><b><i>pg_oid_status</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. It returns the OID of the last INSERT command.</p>
<p><b><i>pg_cmd_status</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. It returns the type of the last command. Possible types are: &quot;INSERT&quot;, &quot;DELETE&quot;, &quot;UPDATE&quot;, &quot;SELECT&quot;.</p>
<p><b><i>pg_direct</i></b><i> (boolean)</i></p>
<p>DBD::Pg specific attribute. Default is false. If true, the query is passed directly to the backend without parsing for placeholders.</p>
<p><b><i>pg_prepare_now</i></b><i> (boolean)</i></p>
<p>DBD::Pg specific attribute. Default is off. If true, the query will be immediately prepared, rather than waiting for the &quot;execute&quot; call.</p>
<p><b><i>pg_prepare_name</i></b><i> (string)</i></p>
<p>DBD::Pg specific attribute. Specifies the name of the prepared statement to use for this statement handle. Not normally needed, see the section on the &quot;prepare&quot; method for more information.</p>
<p><b><i>pg_server_prepare</i></b><i> (boolean)</i></p>
<p>DBD::Pg specific attribute. Indicates if DBD::Pg should attempt to use server-side prepared statements for this statement handle. The default value, true, indicates that prepared statements should be used whenever possible. See the section on the &quot;prepare&quot; method for more information.</p>
<p><b><i>pg_switch_prepared</i></b><i> (integer)</i></p>
<p>DBD::Pg specific attribute. Indicates when DBD::Pg will internally switch from using PQexecParams to PQexecPrepared. In other words, when it will start using server-side prepared statements (assuming all other requirements for them are met). The default value, 2, means that a prepared statement will be prepared and used the second and subsequent time execute is called. To always use PQexecPrepared instead of PQexecParams, set pg_switch_prepared to 1 (this was the default behavior in earlier versions). Setting pg_switch_prepared to 0 will force DBD::Pg to always use PQexecParams.</p>
<p><b><i>pg_placeholder_dollaronly</i></b><i> (boolean)</i></p>
<p>DBD::Pg specific attribute. Defaults to false. When true, question marks inside of the query being prepared are not treated as placeholders. Useful for statements that contain unquoted question marks, such as geometric operators. Note that you may also simply escape question marks with a backslash to prevent them from being treated as placeholders.</p>
<p><b><i>pg_placeholder_nocolons</i></b><i> (boolean)</i></p>
<p>DBD::Pg specific attribute. Defaults to false. When true, colons inside of statements are not treated as placeholders. Useful for statements that contain an array slice. You may also place a backslash directly before the colon to prevent it from being treated as a placeholder.</p>
<p><b><i>pg_async</i></b><i> (integer)</i></p>
<p>DBD::Pg specific attribute. Indicates the current behavior for asynchronous queries. See the section on &quot;Asynchronous Constants&quot; for more information.</p>
<p><b><i>pg_async_status</i></b><i> (integer, read-only)</i></p>
<p>DBD::Pg specific attribute. Returns the current status of an asynchronous command. 0 indicates no asynchronous command is in progress, 1 indicates that an asynchronous command has started and -1 indicated that an asynchronous command has been cancelled.</p>
<p><b><i>RowsInCache</i></b><i></i></p>
<p>Not used by DBD::Pg</p>
<p><b><i>RowCache</i></b><i></i></p>
<p>Not used by DBD::Pg</p>
<p><b><i>CursorName</i></b><i></i></p>
<p>Not used by DBD::Pg. See the note about &quot;Cursors&quot; elsewhere in this document.</p> <h2>FURTHER INFORMATION</h2> <h3>Encoding</h3>
<p>DBD::Pg has extensive support for a client_encoding of UTF-8, and most things like encoding and decoding should happen automatically. If you are using a different encoding, you will need do the encoding and decoding yourself. For this reason, it is highly recommended to always use a client_encoding of UTF-8. The server_encoding can be anything, and no recommendations are made there, other than avoid SQL_ASCII whenever possible.</p> <h3>Transactions</h3>
<p>Transaction behavior is controlled via the &quot;AutoCommit&quot; attribute. For a complete definition of &quot;AutoCommit&quot; please refer to the DBI documentation.</p>
<p>According to the DBI specification the default for &quot;AutoCommit&quot; is a true value. In this mode, any change to the database becomes valid immediately. Any &quot;BEGIN&quot;, &quot;COMMIT&quot; or &quot;ROLLBACK&quot; statements will be rejected. Note that preparing a statement does not always contact the server, as the actual &quot;PREPARE&quot; is usually postponed until the first call to &quot;execute&quot;.</p> <h3>Savepoints</h3>
<p>PostgreSQL version 8.0 introduced the concept of savepoints, which allows transactions to be rolled back to a certain point without affecting the rest of the transaction. DBD::Pg encourages using the following methods to control savepoints:</p>
<p><i>&quot;pg_savepoint&quot;</i><i></i></p>
<p>Creates a savepoint. This will fail unless you are inside of a transaction. The only argument is the name of the savepoint. Note that PostgreSQL DOES allow multiple savepoints with the same name to exist.</p>

<pre>  $dbh-&gt;pg_savepoint(&quot;mysavepoint&quot;);
</pre>
<p><i>&quot;pg_rollback_to&quot;</i><i></i></p>
<p>Rolls the database back to a named savepoint, discarding any work performed after that point. If more than one savepoint with that name exists, rolls back to the most recently created one.</p>

<pre>  $dbh-&gt;pg_rollback_to(&quot;mysavepoint&quot;);
</pre>
<p><i>&quot;pg_release&quot;</i><i></i></p>
<p>Releases (or removes) a named savepoint. If more than one savepoint with that name exists, it will only destroy the most recently created one. Note that all savepoints created after the one being released are also destroyed.</p>

<pre>  $dbh-&gt;pg_release(&quot;mysavepoint&quot;);
</pre> <h3>Asynchronous Queries</h3>
<p>It is possible to send a query to the backend and have your script do other work while the query is running on the backend. Both queries sent by the &quot;do&quot; method, and by the &quot;execute&quot; method can be sent asynchronously. The basic usage is as follows:</p>

<pre>  print &quot;Async do() example:\n&quot;;
  $dbh-&gt;do(&quot;SELECT long_running_query()&quot;, {pg_async =&gt; PG_ASYNC});
  do_something_else();
  {
    if ($dbh-&gt;pg_ready()) {
      $res = $dbh-&gt;pg_result();
      print &quot;Result of do(): $res\n&quot;;
    }
    print &quot;Query is still running...\n&quot;;
    if (cancel_request_received) {
      $dbh-&gt;pg_cancel();
    }
    sleep 1;
    redo;
  }
  print &quot;Async prepare/execute example:\n&quot;;
  $sth = $dbh-&gt;prepare(&quot;SELECT long_running_query(1)&quot;, {pg_async =&gt; PG_ASYNC});
  $sth-&gt;execute();
  ## Changed our mind, cancel and run again:
  $sth = $dbh-&gt;prepare(&quot;SELECT 678&quot;, {pg_async =&gt; PG_ASYNC + PG_OLDQUERY_CANCEL});
  $sth-&gt;execute();
  do_something_else();
  if (!$sth-&gt;pg_ready) {
    do_another_thing();
  }
  ## We wait until it is done, and get the result:
  $res = $dbh-&gt;pg_result();
</pre>
<p><i>Asynchronous Constants</i></p>
<p>There are currently three asynchronous constants automatically exported by DBD::Pg.</p>
<dl> 
<dt>PG_ASYNC</dt> 
<dd>This is a constant for the number 1. It is passed to either the &quot;do&quot; or the &quot;prepare&quot; method as a value to the pg_async key and indicates that the query should be sent asynchronously.</dd> 
<dt>PG_OLDQUERY_CANCEL</dt> 
<dd>This is a constant for the number 2. When passed to either the &quot;do&quot; or the &quot;prepare&quot; method, it causes any currently running asynchronous query to be cancelled and rolled back. It has no effect if no asynchronous query is currently running.</dd> 
<dt>PG_OLDQUERY_WAIT</dt> 
<dd>This is a constant for the number 4. When passed to either the &quot;do&quot; or the &quot;prepare&quot; method, it waits for any currently running asynchronous query to complete. It has no effect if there is no asynchronous query currently running.</dd>
</dl>
<p><i>Asynchronous Methods</i></p>
<dl> 
<dt><b>pg_cancel</b></dt> 
<dd>This database-level method attempts to cancel any currently running asynchronous query. It returns true if the cancel succeeded, and false otherwise. Note that a query that has finished before this method is executed will also return false. <b>WARNING</b>: a successful cancellation may leave the database in an unusable state, so you may need to ROLLBACK or ROLLBACK TO a savepoint. As of version 2.17.0 of DBD::Pg, rollbacks are not done automatically.  <pre>  $result = $dbh-&gt;pg_cancel();
    </pre> </dd> 
<dt><b>pg_ready</b></dt> 
<dd>This method can be called as a database handle method or (for convenience) as a statement handle method. Both simply see if a previously issued asynchronous query has completed yet. It returns true if the statement has finished, in which case you should then call the &quot;pg_result&quot; method. Calls to pg_ready() should only be used when you have other things to do while the query is running. If you simply want to wait until the query is done, do not call <b>pg_ready()</b> over and over, but simply call the <b>pg_result()</b> method.  <pre>  my $time = 0;
  while (!$dbh-&gt;pg_ready) {
    print &quot;Query is still running. Seconds: $time\n&quot;;
    $time++;
    sleep 1;
  }
  $result = $dbh-&gt;pg_result;
    </pre> </dd> 
<dt><b>pg_result</b></dt> 
<dd>This database handle method returns the results of a previously issued asynchronous query. If the query is still running, this method will wait until it has finished. The result returned is the number of rows: the same thing that would have been returned by the asynchronous &quot;do&quot; or &quot;execute&quot; if it had been called without an asynchronous flag.  <pre>  $result = $dbh-&gt;pg_result;
    </pre> </dd> 
<dt><b>pg_send_cancel</b></dt> 
<dd>Send a request to cancel a running asynchronous query to the server. Returns true if this succeeded, false otherwise. The actual outcome of the query still needs to be determined in the ordinary way. If a running query was actually cancelled, &quot;pg_result&quot; will return zero and the &quot;state&quot; method will return 57014.</dd>
</dl>
<p><i>Asynchronous Examples</i></p>
<p>Here are some working examples of asynchronous queries. Note that we'll use the <b>pg_sleep</b> function to emulate a long-running query.</p>

<pre>  use strict;
  use warnings;
  use Time::HiRes 'sleep';
  use DBD::Pg ':async';
  my $dbh = DBI-&gt;connect('dbi:Pg:dbname=postgres', 'postgres', '', {AutoCommit=&gt;0,RaiseError=&gt;1});
  ## Kick off a long running query on the first database:
  my $sth = $dbh-&gt;prepare(&quot;SELECT pg_sleep(?)&quot;, {pg_async =&gt; PG_ASYNC});
  $sth-&gt;execute(5);
  ## While that is running, do some other things
  print &quot;Your query is processing. Thanks for waiting\n&quot;;
  check_on_the_kids(); ## Expensive sub, takes at least three seconds.
  while (!$dbh-&gt;pg_ready) {
    check_on_the_kids();
    ## If the above function returns quickly for some reason, we add a small sleep
    sleep 0.1;
  }
  print &quot;The query has finished. Gathering results\n&quot;;
  my $result = $sth-&gt;pg_result;
  print &quot;Result: $result\n&quot;;
  my $info = $sth-&gt;fetchall_arrayref();
</pre>
<p>Without asynchronous queries, the above script would take about 8 seconds to run: five seconds waiting for the execute to finish, then three for the <b>check_on_the_kids()</b> function to return. With asynchronous queries, the script takes about 6 seconds to run, and gets in two iterations of check_on_the_kids in the process.</p>
<p>Here's an example showing the ability to cancel a long-running query. Imagine two replica databases in different geographic locations over a slow network. You need information as quickly as possible, so you query both at once. When you get an answer, you tell the other one to stop working on your query, as you don't need it anymore.</p>

<pre>  use strict;
  use warnings;
  use Time::HiRes 'sleep';
  use DBD::Pg ':async';
  my $dbhrep1 = DBI-&gt;connect('dbi:Pg:dbname=postgres;host=replica1', 'postgres', '', {AutoCommit=&gt;0,RaiseError=&gt;1});
  my $dbhrep2 = DBI-&gt;connect('dbi:Pg:dbname=postgres;host=replica2', 'postgres', '', {AutoCommit=&gt;0,RaiseError=&gt;1});
  $SQL = &quot;SELECT count(*) FROM largetable WHERE flavor='blueberry'&quot;;
  my $sth1 = $dbhrep1-&gt;prepare($SQL, {pg_async =&gt; PG_ASYNC});
  my $sth2 = $dbhrep2-&gt;prepare($SQL, {pg_async =&gt; PG_ASYNC});
  $sth1-&gt;execute();
  $sth2-&gt;execute();
  my $winner;
  while (!defined $winner) {
    if ($sth1-&gt;pg_ready) {
      $winner = 1;
    }
    elsif ($sth2-&gt;pg_ready) {
      $winner = 2;
    }
    Time::HiRes::sleep 0.05;
  }
  my $count;
  if ($winner == 1) {
    $sth2-&gt;pg_cancel();
    $sth1-&gt;pg_result();
    $count = $sth1-&gt;fetchall_arrayref()-&gt;[0][0];
  }
  else {
    $sth1-&gt;pg_cancel();
    $sth2-&gt;pg_result();
    $count = $sth2-&gt;fetchall_arrayref()-&gt;[0][0];
  }
</pre>
<p><i>Asynchronous Connect</i></p>
<p>Passing a true value for the attribute pg_async_connect to the DBI connect method, e.g.</p>

<pre>  $dbh = DBI-&gt;connect('dbi:Pg:...', $username, $password,
                      { pg_async_connect =&gt; 1 });
</pre>
<p>starts an asynchronous connect. The <b>pg_continue_connect</b> method must be used afterwards to complete the connection establishment process. If the attribute is present but its value is false, an ordinary synchronous connect will be done instead.</p> <h3>Array support</h3>
<p>DBD::Pg allows arrays (as arrayrefs) to be passed in to both the &quot;quote&quot; and the &quot;execute&quot; methods. In both cases, the array is flattened into a string representing a Postgres array.</p>
<p>When fetching rows from a table that contains a column with an array type, the result will be passed back to your script as an arrayref.</p>
<p>To turn off the automatic parsing of returned arrays into arrayrefs, you can set the attribute pg_expand_array, which is true by default.</p>

<pre>  $dbh-&gt;{pg_expand_array} = 0;
</pre> <h3>COPY support</h3>
<p>DBD::Pg allows for quick (bulk) reading and storing of data by using the <b>COPY</b> command. The basic process is to use &quot;$dbh-&gt;do&quot; to issue a COPY command, and then to either add rows using &quot;pg_putcopydata&quot;, or to read them by using &quot;pg_getcopydata&quot;.</p>
<p>The first step is to put the server into &quot;COPY&quot; mode. This is done by sending a complete COPY command to the server, by using the &quot;do&quot; method. For example:</p>

<pre>  $dbh-&gt;do(&quot;COPY foobar FROM STDIN&quot;);
</pre>
<p>This would tell the server to enter a COPY IN mode (yes, that's confusing, but the <i>mode</i> is COPY IN because of the <i>command</i> COPY FROM). It is now ready to receive information via the &quot;pg_putcopydata&quot; method. The complete syntax of the COPY command is more complex and not documented here: the canonical PostgreSQL documentation for COPY can be found at:</p>
<p>http://www.postgresql.org/docs/current/static/sql-copy.html</p>
<p>Once a COPY command has been issued, no other SQL commands are allowed until &quot;pg_putcopyend&quot; has been issued (for COPY FROM), or the final &quot;pg_getcopydata&quot; has been called (for COPY TO).</p>
<p>Note: All other COPY methods (pg_putline, pg_getline, etc.) are now heavily deprecated in favor of the pg_getcopydata, pg_putcopydata, and pg_putcopyend methods.</p>
<p><b><i>pg_getcopydata</i></b><i></i></p>
<p>Used to retrieve data from a table after the server has been put into a COPY OUT mode by calling &quot;COPY tablename TO STDOUT&quot;. Data is always returned one data row at a time. Note that the server will add a newline to each returned row.</p>
<p>The first argument to pg_getcopydata is the variable into which the data will be stored (this variable should not be undefined, or it may throw a warning, although it may be a reference). The pg_getcopydata method returns a number greater than 1 indicating the new size of the variable, or a -1 when the COPY has finished. Once a -1 has been returned, no other action is necessary, as COPY mode will have already terminated. Example:</p>

<pre>  $dbh-&gt;do(&quot;COPY mytable TO STDOUT&quot;);
  my @data;
  my $x=0;
  1 while $dbh-&gt;pg_getcopydata($data[$x++]) &gt;= 0;
</pre>
<p>There is also a variation of this method called <b>pg_getcopydata_async</b>, which, as the name suggests, returns immediately. The only difference from the original method is that this version may return a 0, indicating that the row is not ready to be delivered yet. When this happens, the variable has not been changed, and you will need to call the method again until you get a non-zero result. (Data is still always returned one data row at a time.)</p>
<p><b><i>pg_putcopydata</i></b><i></i></p>
<p>Used to put data into a table after the server has been put into COPY IN mode by calling &quot;COPY tablename FROM STDIN&quot;. The only argument is the data you want inserted. Issue a <b>pg_putcopyend()</b> when you have added all your rows.</p>
<p>The default delimiter is a tab character, but this can be changed in the COPY statement. Returns a 1 on successful input. Examples:</p>

<pre>  ## Simple example:
  $dbh-&gt;do(&quot;COPY mytable FROM STDIN&quot;);
  $dbh-&gt;pg_putcopydata(&quot;123\tPepperoni\t3\n&quot;);
  $dbh-&gt;pg_putcopydata(&quot;314\tMushroom\t8\n&quot;);
  $dbh-&gt;pg_putcopydata(&quot;6\tAnchovies\t100\n&quot;);
  $dbh-&gt;pg_putcopyend();
  ## This example uses explicit columns and a custom delimiter
  $dbh-&gt;do(&quot;COPY mytable(flavor, slices) FROM STDIN WITH DELIMITER '~'&quot;);
  $dbh-&gt;pg_putcopydata(&quot;Pepperoni~123\n&quot;);
  $dbh-&gt;pg_putcopydata(&quot;Mushroom~314\n&quot;);
  $dbh-&gt;pg_putcopydata(&quot;Anchovies~6\n&quot;);
  $dbh-&gt;pg_putcopyend();
</pre>
<p><b><i>pg_putcopyend</i></b><i></i></p>
<p>When you are finished with pg_putcopydata, call pg_putcopyend to let the server know that you are done, and it will return to a normal, non-COPY state. Returns a 1 on success. This method will fail if called when not in COPY IN mode.</p> <h3>Postgres limits</h3>
<p>For convenience, DBD::Pg can export certain constants representing the limits of Postgres data types. To use them, just add &quot;:pg_limits&quot; when DBD::Pg is used:</p>

<pre>  use DBD::Pg qw/:pg_limits/;
</pre>
<p>The constants and their values are:</p>

<pre>  PG_MIN_SMALLINT    -32768
  PG_MAX_SMALLINT     32767
  PG_MIN_INTEGER     -2147483648
  PG_MAX_INTEGER      2147483647
  PG_MIN_BIGINT      -9223372036854775808
  PG_MAX_BIGINT       9223372036854775807
  PG_MIN_SMALLSERIAL  1
  PG_MAX_SMALLSERIAL  32767
  PG_MIN_SERIAL       1
  PG_MAX_SERIAL       2147483647
  PG_MIN_BIGSERIAL    1
  PG_MAX_BIGSERIAL    9223372036854775807
</pre> <h3>Large Objects</h3>
<p>DBD::Pg supports all largeobject functions provided by libpq via the &quot;$dbh-&gt;pg_lo*&quot; methods. Please note that access to a large object, even read-only large objects, must be put into a transaction.</p>
<p>If DBD::Pg is compiled against and connected to PostgreSQL 9.3 or newer, and your Perl has 64-bit integers, it will use the 64-bit variants of the seek, tell and truncate methods.</p> <h3>Cursors</h3>
<p>Although PostgreSQL supports cursors, they have not been used in the current implementation. When DBD::Pg was created, cursors in PostgreSQL could only be used inside a transaction block. Because only one transaction block at a time is allowed, this would have implied the restriction not to use any nested &quot;SELECT&quot; statements. Therefore the &quot;execute&quot; method fetches all data at once into data structures located in the front-end application. This fact must to be considered when selecting large amounts of data!</p>
<p>You can use cursors in your application, but you'll need to do a little work. First you must declare your cursor. Now you can issue queries against the cursor, then select against your queries. This typically results in a double loop, like this:</p>

<pre>  # WITH HOLD is not needed if AutoCommit is off
  $dbh-&gt;do(&quot;DECLARE csr CURSOR WITH HOLD FOR $sql&quot;);
  while (1) {
    my $sth = $dbh-&gt;prepare(&quot;fetch 1000 from csr&quot;);
    $sth-&gt;execute;
    last if 0 == $sth-&gt;rows;
    while (my $row = $sth-&gt;fetchrow_hashref) {
      # Do something with the data.
    }
  }
  $dbh-&gt;do(&quot;CLOSE csr&quot;);
</pre> <h3>Datatype bool</h3>
<p>The current implementation of PostgreSQL returns 't' for true and 'f' for false. From the Perl point of view, this is a rather unfortunate choice. DBD::Pg therefore translates the result for the &quot;BOOL&quot; data type in a Perlish manner: 'f' becomes the number 0 and 't' becomes the number 1. This way the application does not have to check the database-specific returned values for the data-type &quot;BOOL&quot; because Perl treats 0 as false and 1 as true. You may set the pg_bool_tf attribute to a true value to change the values back to 't' and 'f' if you wish.</p>
<p>Boolean values can be passed to PostgreSQL as TRUE, 't', 'true', 'y', 'yes' or '1' for true and FALSE, 'f', 'false', 'n', 'no' or '0' for false.</p>
<p>On Perl 5.36 and newer, distinguished boolean values (see &quot;is_bool&quot; in builtin) can be used as placeholder values. They will be sent as 1 and 0, or &quot;t&quot; and &quot;f&quot; if &quot;pg_bool_tf&quot; is set to a true value.</p>
<p>On older versions of Perl, false values returned by built-in operators (such as &quot;!!0&quot;) must be converted to one of the above false values, or bound with &quot;pg_type =&gt; PG_BOOL&quot;, since they stringify to the empty string.</p> <h3>Schema support</h3>
<p>The PostgreSQL schema concept may differ from those of other databases. In a nutshell, a schema is a named collection of objects within a single database. Please refer to the PostgreSQL documentation for more details:</p>
<p>&lt;http://www.postgresql.org/docs/current/static/ddl-schemas.html&gt;</p>
<p>DBD::Pg does not provide explicit support for PostgreSQL schemas. However, schema functionality may be used without any restrictions by explicitly addressing schema objects, e.g.</p>

<pre>  my $res = $dbh-&gt;selectall_arrayref(&quot;SELECT * FROM my_schema.my_table&quot;);
</pre>
<p>or by manipulating the schema search path with &quot;SET search_path&quot;, e.g.</p>

<pre>  $dbh-&gt;do(&quot;SET search_path TO my_schema, public&quot;);
</pre> <h2>SEE ALSO</h2>
<p>The <b>DBI</b> module</p> <h2>BUGS</h2>
<p>To report a bug, or view the current list of bugs, please visit https://github.com/bucardo/dbdpg/issues</p> <h2>DEVELOPMENT</h2>
<p>Pull requests can be submitted to github. Detailed information on how to help out with this module can be found in the README.dev file. The latest development version can be obtained via: git clone git://github.com/bucardo/dbdpg.git</p> <h2>AUTHORS</h2>
<p>DBI by Tim Bunce &lt;http://www.tim.bunce.name&gt;</p>
<p>The original DBD-Pg was by Edmund Mergl (E.Mergl@bawue.de) and Jeffrey W. Baker (jwbaker@acm.org). Major developers include David Wheeler &lt;david@justatheory.com&gt;, Jason Stewart &lt;jason@openinformatics.com&gt;, Bruce Momjian &lt;pgman@candle.pha.pa.us&gt;, and Greg Sabino Mullane &lt;greg@turnstep.com&gt;, with help from many others: see the Changes file (&lt;http://search.cpan.org/dist/DBD-Pg/Changes&gt;) for a complete list.</p>
<p>Parts of this package were originally copied from DBI and DBD-Oracle.</p>
<p><b>Mailing List</b></p>
<p>The current maintainers may be reached through the 'dbd-pg' mailing list: &lt;dbd-pg@perl.org&gt;. Subscribe by sending an email to dbd-pg-subscribe@perl.org. Visit the archives at http://grokbase.com/g/perl/dbd-pg</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 1994-2026, Greg Sabino Mullane</p>
<p>This module (DBD::Pg) is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
