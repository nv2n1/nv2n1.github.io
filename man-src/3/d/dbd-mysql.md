---
title: "DBD::mysql(3)"
name: "dbd-mysql"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-mysql/"
description: "DBD::mysql – MySQL driver for the Perl5 Database Interface (DBI)"
---

<p>DBD::mysql – MySQL driver for the Perl5 Database Interface (DBI)</p> <h2>SYNOPSIS</h2>
<pre><code>    use DBI;
    my $dsn = "DBI:mysql:database=$database;host=$hostname;port=$port";
    my $dbh = DBI-&gt;connect($dsn, $user, $password);
    my $sth = $dbh-&gt;prepare(
        'SELECT id, first_name, last_name FROM authors WHERE last_name = ?')
        or die "prepare statement failed: $dbh-&gt;errstr()";
    $sth-&gt;execute('Eggers') or die "execution failed: $dbh-&gt;errstr()";
    print $sth-&gt;rows . " rows found.\n";
    while (my $ref = $sth-&gt;fetchrow_hashref()) {
        print "Found a row: id = $ref-&gt;{'id'}, fn = $ref-&gt;{'first_name'}\n";
    }
    $sth-&gt;finish;</code></pre><h2>EXAMPLE</h2>
<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use DBI;
  # Connect to the database.
  my $dbh = DBI-&gt;connect(&quot;DBI:mysql:database=test;host=localhost&quot;,
                         &quot;joe&quot;, &quot;joe's password&quot;,
                         {'RaiseError' =&gt; 1});
  # Drop table 'foo'. This may fail, if 'foo' doesn't exist
  # Thus we put an eval around it.
  eval { $dbh-&gt;do(&quot;DROP TABLE foo&quot;) };
  print &quot;Dropping foo failed: $@\n&quot; if $@;
  # Create a new table 'foo'. This must not fail, thus we don't
  # catch errors.
  $dbh-&gt;do(&quot;CREATE TABLE foo (id INTEGER, name VARCHAR(20))&quot;);
  # INSERT some data into 'foo'. We are using $dbh-&gt;quote() for
  # quoting the name.
  $dbh-&gt;do(&quot;INSERT INTO foo VALUES (1, &quot; . $dbh-&gt;quote(&quot;Tim&quot;) . &quot;)&quot;);
  # same thing, but using placeholders (recommended!)
  $dbh-&gt;do(&quot;INSERT INTO foo VALUES (?, ?)&quot;, undef, 2, &quot;Jochen&quot;);
  # now retrieve data from the table.
  my $sth = $dbh-&gt;prepare(&quot;SELECT * FROM foo&quot;);
  $sth-&gt;execute();
  while (my $ref = $sth-&gt;fetchrow_hashref()) {
    print &quot;Found a row: id = $ref-&gt;{'id'}, name = $ref-&gt;{'name'}\n&quot;;
  }
  $sth-&gt;finish();
  # Disconnect from the database.
  $dbh-&gt;disconnect();
</pre> <h2>DESCRIPTION</h2>
<p><b>DBD::mysql</b> is the Perl5 Database Interface driver for the MySQL database. In other words: DBD::mysql is an interface between the Perl programming language and the MySQL programming API that comes with the MySQL relational database management system. Most functions provided by this programming API are supported. Some rarely used functions are missing, mainly because no-one ever requested them. :-)</p>
<p>In what follows we first discuss the use of DBD::mysql, because this is what you will need the most. For installation, see the separate document DBD::mysql::INSTALL. See &quot;EXAMPLE&quot; for a simple example above.</p>
<p>From perl you activate the interface with the statement</p>

<pre>  use DBI;
</pre>
<p>After that you can connect to multiple MySQL database servers and send multiple queries to any of them via a simple object oriented interface. Two types of objects are available: database handles and statement handles. Perl returns a database handle to the connect method like so:</p>

<pre>  $dbh = DBI-&gt;connect(&quot;DBI:mysql:database=$db;host=$host&quot;,
    $user, $password, {RaiseError =&gt; 1});
</pre>
<p>Once you have connected to a database, you can execute SQL statements with:</p>

<pre>  my $query = sprintf(&quot;INSERT INTO foo VALUES (%d, %s)&quot;,
                      $number, $dbh-&gt;quote(&quot;name&quot;));
  $dbh-&gt;do($query);
</pre>
<p>See DBI for details on the quote and do methods. An alternative approach is</p>

<pre>  $dbh-&gt;do(&quot;INSERT INTO foo VALUES (?, ?)&quot;, undef,
           $number, $name);
</pre>
<p>in which case the quote method is executed automatically. See also the bind_param method in DBI. See &quot;DATABASE HANDLES&quot; below for more details on database handles.</p>
<p>If you want to retrieve results, you need to create a so-called statement handle with:</p>

<pre>  $sth = $dbh-&gt;prepare(&quot;SELECT * FROM $table&quot;);
  $sth-&gt;execute();
</pre>
<p>This statement handle can be used for multiple things. First of all you can retrieve a row of data:</p>

<pre>  my $row = $sth-&gt;fetchrow_hashref();
</pre>
<p>If your table has columns ID and NAME, then $row will be hash ref with keys ID and NAME. See &quot;STATEMENT HANDLES&quot; below for more details on statement handles.</p>
<p>But now for a more formal approach:</p> <h3>Class Methods</h3>
<dl> 
<dt><b>connect</b></dt> 
<dd> <pre>    use DBI;
    $dsn = &quot;DBI:mysql:$database&quot;;
    $dsn = &quot;DBI:mysql:database=$database;host=$hostname&quot;;
    $dsn = &quot;DBI:mysql:database=$database;host=$hostname;port=$port&quot;;
    $dbh = DBI-&gt;connect($dsn, $user, $password);
    </pre> <p>The &quot;database&quot; is not a required attribute, but please note that MySQL has no such thing as a default database. If you don't specify the database at connection time your active database will be null and you'd need to prefix your tables with the database name; i.e. 'SELECT * FROM mydb.mytable'.</p> <p>This is similar to the behavior of the mysql command line client. Also, 'SELECT <b>DATABASE()</b>' will return the current database active for the handle.</p> </dd>
</dl> <dl> 
<dt>host</dt> 
 
<dt>port</dt> 
<dd>The hostname, if not specified or specified as '' or 'localhost', will default to a MySQL server running on the local machine using the default for the UNIX socket. To connect to a MySQL server on the local machine via TCP, you must specify the loopback IP address (127.0.0.1) as the host. <p>Should the MySQL server be running on a non-standard port number, you may explicitly state the port number to connect to in the &quot;hostname&quot; argument, by concatenating the <i>hostname</i> and <i>port number</i> together separated by a colon ( &quot;:&quot; ) character or by using the &quot;port&quot; argument.</p> <p>To connect to a MySQL server on localhost using TCP/IP, you must specify the hostname as 127.0.0.1 (with the optional port).</p> <p>When connecting to a MySQL Server with IPv6, a bracketed IPv6 address should be used. Example DSN:</p>  <pre>  my $dsn = &quot;DBI:mysql:;host=[1a12:2800:6f2:85::f20:8cf];port=3306&quot;;
    </pre> </dd> 
<dt>mysql_client_found_rows</dt> 
<dd>If TRUE (Default), sets the CLIENT_FOUND_ROWS flag when connecting to MySQL. This causes UPDATE statements to return the number of rows *matched*, not the number of rows actually changed. <p>If you want the number of rows changed in response to an UPDATE statement, specify &quot;mysql_client_found_rows=0&quot; in the DSN.</p> </dd> 
<dt>mysql_compression</dt> 
<dd>If your DSN contains the option &quot;mysql_compression=1&quot;, then the communication between client and server will be compressed.</dd> 
<dt>mysql_connect_timeout</dt> 
<dd>If your DSN contains the option &quot;mysql_connect_timeout=##&quot;, the connect request to the server will timeout if it has not been successful after the given number of seconds.</dd> 
<dt>mysql_write_timeout</dt> 
<dd>If your DSN contains the option &quot;mysql_write_timeout=##&quot;, the write operation to the server will timeout if it has not been successful after the given number of seconds.</dd> 
<dt>mysql_read_timeout</dt> 
<dd>If your DSN contains the option &quot;mysql_read_timeout=##&quot;, the read operation to the server will timeout if it has not been successful after the given number of seconds.</dd> 
<dt>mysql_init_command</dt> 
<dd>If your DSN contains the option &quot;mysql_init_command=##&quot;, then this SQL statement is executed when connecting to the MySQL server. It is automatically re-executed if reconnection occurs.</dd> 
<dt>mysql_skip_secure_auth</dt> 
<dd>This option is for older mysql databases that don't have secure auth set.</dd> 
<dt>mysql_read_default_file</dt> 
 
<dt>mysql_read_default_group</dt> 
<dd>These options can be used to read a config file like /etc/my.cnf or ~/.my.cnf. By default MySQL's C client library doesn't use any config files unlike the client programs (mysql, mysqladmin, ...) that do, but outside of the C client library. Thus you need to explicitly request reading a config file, as in  <pre>    $dsn = &quot;DBI:mysql:test;mysql_read_default_file=/home/joe/my.cnf&quot;;
    $dbh = DBI-&gt;connect($dsn, $user, $password)
    </pre> <p>The option mysql_read_default_group can be used to specify the default group in the config file: Usually this is the <i>client</i> group, but see the following example:</p>  <pre>    [client]
    host=localhost
    [perl]
    host=perlhost
    </pre> <p>(Note the order of the entries! The example won't work, if you reverse the [client] and [perl] sections!)</p> <p>If you read this config file, then you'll be typically connected to <i>localhost</i>. However, by using</p>  <pre>    $dsn = &quot;DBI:mysql:test;mysql_read_default_group=perl;&quot;
        . &quot;mysql_read_default_file=/home/joe/my.cnf&quot;;
    $dbh = DBI-&gt;connect($dsn, $user, $password);
    </pre> <p>you'll be connected to <i>perlhost</i>. Note that if you specify a default group and do not specify a file, then the default config files will all be read. See the documentation of the C function <b>mysql_options()</b> for details.</p> </dd> 
<dt>mysql_socket</dt> 
<dd>It is possible to choose the Unix socket that is used for connecting to the server. This is done, for example, with  <pre>    mysql_socket=/dev/mysql
    </pre> <p>Usually there's no need for this option, unless you are using another location for the socket than that built into the client.</p> </dd> 
<dt>mysql_ssl</dt> 
<dd>A true value turns on the CLIENT_SSL flag when connecting to the MySQL server and enforce SSL encryption. A false value (which is default) disable SSL encryption with the MySQL server. <p>When enabling SSL encryption you should set also other SSL options, at least mysql_ssl_ca_file or mysql_ssl_ca_path.</p>  <pre>  mysql_ssl=1 mysql_ssl_verify_server_cert=1 mysql_ssl_ca_file=/path/to/ca_cert.pem
    </pre> <p>This means that your communication with the server will be encrypted.</p> <p>Please note that this can only work if you enabled SSL when compiling DBD::mysql; this is the default starting version 4.034. See DBD::mysql::INSTALL for more details.</p> </dd> 
<dt>mysql_ssl_ca_file</dt> 
<dd>The path to a file in PEM format that contains a list of trusted SSL certificate authorities. <p>When set MySQL server certificate is checked that it is signed by some CA certificate in the list. Common Name value is not verified unless &quot;mysql_ssl_verify_server_cert&quot; is enabled.</p> </dd> 
<dt>mysql_ssl_ca_path</dt> 
<dd>The path to a directory that contains trusted SSL certificate authority certificates in PEM format. <p>When set MySQL server certificate is checked that it is signed by some CA certificate in the list. Common Name value is not verified unless &quot;mysql_ssl_verify_server_cert&quot; is enabled.</p> <p>Please note that this option is supported only if your MySQL client was compiled with OpenSSL library, and not with default yaSSL library.</p> </dd> 
<dt>mysql_ssl_verify_server_cert</dt> 
<dd>Checks the server's Common Name value in the certificate that the server sends to the client. The client verifies that name against the host name the client uses for connecting to the server, and the connection fails if there is a mismatch. For encrypted connections, this option helps prevent man-in-the-middle attacks. <p>Verification of the host name is disabled by default.</p> </dd> 
<dt>mysql_ssl_client_key</dt> 
<dd>The name of the SSL key file in PEM format to use for establishing a secure connection.</dd> 
<dt>mysql_ssl_client_cert</dt> 
<dd>The name of the SSL certificate file in PEM format to use for establishing a secure connection.</dd> 
<dt>mysql_ssl_cipher</dt> 
<dd>A list of permissible ciphers to use for connection encryption. If no cipher in the list is supported, encrypted connections will not work.  <pre>  mysql_ssl_cipher=AES128-SHA
  mysql_ssl_cipher=DHE-RSA-AES256-SHA:AES128-SHA
    </pre> </dd> 
<dt>mysql_ssl_optional</dt> 
<dd>Setting &quot;mysql_ssl_optional&quot; to true disables strict SSL enforcement and makes SSL connection optional. This option opens security hole for man-in-the-middle attacks. Default value is false which means that &quot;mysql_ssl&quot; set to true enforce SSL encryption. <p>This option was introduced in 4.043 version of DBD::mysql. Due to The BACKRONYM &lt;http://backronym.fail/&gt; and The Riddle &lt;http://riddle.link/&gt; vulnerabilities in libmysqlclient library, enforcement of SSL encryption was not possbile and therefore &quot;mysql_ssl_optional=1&quot; was effectively set for all DBD::mysql versions prior to 4.043. Starting with 4.043, DBD::mysql with &quot;mysql_ssl=1&quot; could refuse connection to MySQL server if underlaying libmysqlclient library is vulnerable. Option &quot;mysql_ssl_optional&quot; can be used to make SSL connection vulnerable.</p> </dd> 
<dt>mysql_server_pubkey</dt> 
<dd>Path to the RSA public key of the server. This is used for the sha256_password and caching_sha2_password authentication plugins.</dd> 
<dt>mysql_get_server_pubkey</dt> 
<dd>Setting &quot;mysql_get_server_pubkey&quot; to true requests the public RSA key of the server.</dd> 
<dt>mysql_local_infile</dt> 
<dd>The LOCAL capability for LOAD DATA may be disabled in the MySQL client library by default. If your DSN contains the option &quot;mysql_local_infile=1&quot;, LOAD DATA LOCAL will be enabled. (However, this option is *ineffective* if the server has also been configured to disallow LOCAL.)</dd> 
<dt>mysql_multi_statements</dt> 
<dd>Support for multiple statements separated by a semicolon (;) may be enabled by using this option. Enabling this option may cause problems if server-side prepared statements are also enabled.</dd> 
<dt>mysql_server_prepare</dt> 
<dd>This option is used to enable server side prepared statements. <p>To use server side prepared statements, all you need to do is set the variable mysql_server_prepare in the connect:</p>  <pre>  $dbh = DBI-&gt;connect(
    &quot;DBI:mysql:database=test;host=localhost;mysql_server_prepare=1&quot;,
    &quot;&quot;,
    &quot;&quot;,
    { RaiseError =&gt; 1, AutoCommit =&gt; 1 }
  );
    </pre> <p>or:</p>  <pre>  $dbh = DBI-&gt;connect(
    &quot;DBI:mysql:database=test;host=localhost&quot;,
    &quot;&quot;,
    &quot;&quot;,
    { RaiseError =&gt; 1, AutoCommit =&gt; 1, mysql_server_prepare =&gt; 1 }
  );
    </pre> <p>There are many benefits to using server side prepare statements, mostly if you are performing many inserts because of that fact that a single statement is prepared to accept multiple insert values.</p> <p>To make sure that the 'make test' step tests whether server prepare works, you just need to export the env variable MYSQL_SERVER_PREPARE:</p>  <pre>  export MYSQL_SERVER_PREPARE=1
    </pre> <p>Please note that mysql server cannot prepare or execute some prepared statements. In this case DBD::mysql fallbacks to normal non-prepared statement and tries again.</p> </dd> 
<dt>mysql_server_prepare_disable_fallback</dt> 
<dd>This option disable fallback to normal non-prepared statement when mysql server does not support execution of current statement as prepared. <p>Useful when you want to be sure that statement is going to be executed as server side prepared. Error message and code in case of failure is propagated back to DBI.</p> </dd> 
<dt>mysql_embedded_options</dt> 
<dd>The option &lt;mysql_embedded_options&gt; can be used to pass 'command-line' options to embedded server. <p>Example:</p>  <pre>  use DBI;
  $testdsn=&quot;DBI:mysqlEmb:database=test;mysql_embedded_options=--help,--verbose&quot;;
  $dbh = DBI-&gt;connect($testdsn,&quot;a&quot;,&quot;b&quot;);
    </pre> <p>This would cause the command line help to the embedded MySQL server library to be printed.</p> </dd> 
<dt>mysql_embedded_groups</dt> 
<dd>The option &lt;mysql_embedded_groups&gt; can be used to specify the groups in the config file(<i>my.cnf</i>) which will be used to get options for embedded server. If not specified [server] and [embedded] groups will be used. <p>Example:</p>  <pre>  $testdsn=&quot;DBI:mysqlEmb:database=test;mysql_embedded_groups=embedded_server,common&quot;;
    </pre> </dd> 
<dt>mysql_conn_attrs</dt> 
<dd>The option &lt;mysql_conn_attrs&gt; is a hash of attribute names and values which can be used to send custom connection attributes to the server. Some attributes like '_os', '_platform', '_client_name' and '_client_version' are added by libmysqlclient and 'program_name' is added by DBD::mysql. <p>You can then later read these attributes from the performance schema tables which can be quite helpful for profiling your database or creating statistics. You'll have to use a MySQL 5.6 server and libmysqlclient or newer to leverage this feature.</p>  <pre>  my $dbh= DBI-&gt;connect($dsn, $user, $password,
    { AutoCommit =&gt; 0,
      mysql_conn_attrs =&gt; {
        foo =&gt; 'bar',
        wiz =&gt; 'bang'
      },
    });
    </pre> <p>Now you can select the results from the performance schema tables. You can do this in the same session, but also afterwards. It can be very useful to answer questions like 'which script sent this query?'.</p>  <pre>  my $results = $dbh-&gt;selectall_hashref(
    'SELECT * FROM performance_schema.session_connect_attrs',
    'ATTR_NAME'
  );
    </pre> <p>This returns:</p>  <pre>  $result = {
    'foo' =&gt; {
        'ATTR_VALUE'       =&gt; 'bar',
        'PROCESSLIST_ID'   =&gt; '3',
        'ATTR_NAME'        =&gt; 'foo',
        'ORDINAL_POSITION' =&gt; '6'
    },
    'wiz' =&gt; {
        'ATTR_VALUE'       =&gt; 'bang',
        'PROCESSLIST_ID'   =&gt; '3',
        'ATTR_NAME'        =&gt; 'wiz',
        'ORDINAL_POSITION' =&gt; '3'
    },
    'program_name' =&gt; {
        'ATTR_VALUE'       =&gt; './foo.pl',
        'PROCESSLIST_ID'   =&gt; '3',
        'ATTR_NAME'        =&gt; 'program_name',
        'ORDINAL_POSITION' =&gt; '5'
    },
    '_client_name' =&gt; {
        'ATTR_VALUE'       =&gt; 'libmysql',
        'PROCESSLIST_ID'   =&gt; '3',
        'ATTR_NAME'        =&gt; '_client_name',
        'ORDINAL_POSITION' =&gt; '1'
    },
    '_client_version' =&gt; {
        'ATTR_VALUE'       =&gt; '5.6.24',
        'PROCESSLIST_ID'   =&gt; '3',
        'ATTR_NAME'        =&gt; '_client_version',
        'ORDINAL_POSITION' =&gt; '7'
    },
    '_os' =&gt; {
        'ATTR_VALUE'       =&gt; 'osx10.8',
        'PROCESSLIST_ID'   =&gt; '3',
        'ATTR_NAME'        =&gt; '_os',
        'ORDINAL_POSITION' =&gt; '0'
    },
    '_pid' =&gt; {
        'ATTR_VALUE'       =&gt; '59860',
        'PROCESSLIST_ID'   =&gt; '3',
        'ATTR_NAME'        =&gt; '_pid',
        'ORDINAL_POSITION' =&gt; '2'
    },
    '_platform' =&gt; {
        'ATTR_VALUE'       =&gt; 'x86_64',
        'PROCESSLIST_ID'   =&gt; '3',
        'ATTR_NAME'        =&gt; '_platform',
        'ORDINAL_POSITION' =&gt; '4'
    }
  };
    </pre> </dd>
</dl>  <h3>Private MetaData Methods</h3>
<dl> 
<dt><b>ListDBs</b></dt> 
<dd> <pre>    my $drh = DBI-&gt;install_driver(&quot;mysql&quot;);
    @dbs = $drh-&gt;func(&quot;$hostname:$port&quot;, '_ListDBs');
    @dbs = $drh-&gt;func($hostname, $port, '_ListDBs');
    @dbs = $dbh-&gt;func('_ListDBs');
    </pre> <p>Returns a list of all databases managed by the MySQL server running on $hostname, port $port. This is a legacy method. Instead, you should use the portable method</p>  <pre>    @dbs = DBI-&gt;data_sources(&quot;mysql&quot;);
    </pre> </dd>
</dl> <h2>DATABASE HANDLES</h2>
<p>The DBD::mysql driver supports the following attributes of database handles (read only):</p>

<pre>  $errno = $dbh-&gt;{'mysql_errno'};
  $error = $dbh-&gt;{'mysql_error'};
  $info = $dbh-&gt;{'mysql_hostinfo'};
  $info = $dbh-&gt;{'mysql_info'};
  $insertid = $dbh-&gt;{'mysql_insertid'};
  $info = $dbh-&gt;{'mysql_protoinfo'};
  $info = $dbh-&gt;{'mysql_serverinfo'};
  $info = $dbh-&gt;{'mysql_stat'};
  $threadId = $dbh-&gt;{'mysql_thread_id'};
</pre>
<p>These correspond to <b>mysql_errno()</b>, <b>mysql_error()</b>, <b>mysql_get_host_info()</b>, <b>mysql_info()</b>, <b>mysql_insert_id()</b>, <b>mysql_get_proto_info()</b>, <b>mysql_get_server_info()</b>, <b>mysql_stat()</b> and <b>mysql_thread_id()</b>, respectively.</p>
<dl> 
<dt>mysql_clientinfo</dt> 
<dd>List information of the MySQL client library that DBD::mysql was built against:  <pre>  print &quot;$dbh-&gt;{mysql_clientinfo}\n&quot;;
  5.2.0-MariaDB
    </pre> </dd> 
<dt>mysql_clientversion</dt> 
<dd> <pre>  print &quot;$dbh-&gt;{mysql_clientversion}\n&quot;;
  50200
    </pre> </dd> 
<dt>mysql_serverversion</dt> 
<dd> <pre>  print &quot;$dbh-&gt;{mysql_serverversion}\n&quot;;
  50200
    </pre> </dd> 
<dt>mysql_dbd_stats</dt> 
<dd> <pre>  $info_hashref = $dbh-&gt;{mysql_dbd_stats};
    </pre> <p>DBD::mysql keeps track of some statistics in the mysql_dbd_stats attribute. The following stats are being maintained:</p> </dd>
</dl> <dl> 
<dt>auto_reconnects_ok</dt> 
<dd>The number of times that DBD::mysql successfully reconnected to the mysql server.</dd> 
<dt>auto_reconnects_failed</dt> 
<dd>The number of times that DBD::mysql tried to reconnect to mysql but failed.</dd>
</dl> 
<p>The DBD::mysql driver also supports the following attributes of database handles (read/write):</p>
<dl> 
<dt>mysql_auto_reconnect</dt> 
<dd>This attribute determines whether DBD::mysql will automatically reconnect to mysql if the connection be lost. This feature defaults to off; however, if either the GATEWAY_INTERFACE or MOD_PERL environment variable is set, DBD::mysql will turn mysql_auto_reconnect on. Setting mysql_auto_reconnect to on is not advised if 'lock tables' is used because if DBD::mysql reconnect to mysql all table locks will be lost. This attribute is ignored when AutoCommit is turned off, and when AutoCommit is turned off, DBD::mysql will not automatically reconnect to the server. <p>It is also possible to set the default value of the &quot;mysql_auto_reconnect&quot; attribute for the $dbh by passing it in the &quot;\%attr&quot; hash for &quot;DBI-&quot;connect&gt;.</p>  <pre>  $dbh-&gt;{mysql_auto_reconnect} = 1;
    </pre> <p>or</p>  <pre>  my $dbh = DBI-&gt;connect($dsn, $user, $password, {
     mysql_auto_reconnect =&gt; 1,
  });
    </pre> <p>Note that if you are using a module or framework that performs reconnections for you (for example DBIx::Connector in fixup mode), this value must be set to 0.</p> </dd> 
<dt>mysql_use_result</dt> 
<dd>This attribute forces the driver to use mysql_use_result rather than mysql_store_result. The former is faster and less memory consuming, but tends to block other processes. mysql_store_result is the default due to that fact storing the result is expected behavior with most applications. <p>It is possible to set the default value of the &quot;mysql_use_result&quot; attribute for the $dbh via the DSN:</p>  <pre>  $dbh = DBI-&gt;connect(&quot;DBI:mysql:test;mysql_use_result=1&quot;, &quot;root&quot;, &quot;&quot;);
    </pre> <p>You can also set it after creation of the database handle:</p>  <pre>   $dbh-&gt;{mysql_use_result} = 0; # disable
   $dbh-&gt;{mysql_use_result} = 1; # enable
    </pre> <p>You can also set or unset the &quot;mysql_use_result&quot; setting on your statement handle, when creating the statement handle or after it has been created. See &quot;STATEMENT HANDLES&quot;.</p> </dd> 
<dt>mysql_enable_utf8</dt> 
<dd>This attribute determines whether DBD::mysql should assume strings stored in the database are utf8. This feature defaults to off. <p>When set, a data retrieved from a textual column type (char, varchar, etc) will have the UTF-8 flag turned on if necessary. This enables character semantics on that string. You will also need to ensure that your database / table / column is configured to use UTF8. See for more information the chapter on character set support in the MySQL manual: &lt;http://dev.mysql.com/doc/refman/5.7/en/charset.html&gt;</p> <p>Additionally, turning on this flag tells MySQL that incoming data should be treated as UTF-8. This will only take effect if used as part of the call to <b>connect()</b>. If you turn the flag on after connecting, you will need to issue the command &quot;SET NAMES utf8&quot; to get the same effect.</p> </dd> 
<dt>mysql_enable_utf8mb4</dt> 
<dd>This is similar to mysql_enable_utf8, but is capable of handling 4-byte UTF-8 characters.</dd> 
<dt>mysql_bind_type_guessing</dt> 
<dd>This attribute causes the driver (emulated prepare statements) to attempt to guess if a value being bound is a numeric value, and if so, doesn't quote the value. This was created by Dragonchild and is one way to deal with the performance issue of using quotes in a statement that is inserting or updating a large numeric value. This was previously called &quot;unsafe_bind_type_guessing&quot; because it is experimental. I have successfully run the full test suite with this option turned on, the name can now be simply &quot;mysql_bind_type_guessing&quot;. <p>CAVEAT: Even though you can insert an integer value into a character column, if this column is indexed, if you query that column with the integer value not being quoted, it will not use the index:</p>  <pre>    MariaDB [test]&gt; explain select * from test where value0 = '3' \G
    *************************** 1. row ***************************
               id: 1
      select_type: SIMPLE
            table: test
             type: ref
    possible_keys: value0
              key: value0
          key_len: 13
              ref: const
             rows: 1
            Extra: Using index condition
    1 row in set (0.00 sec)
    MariaDB [test]&gt; explain select * from test where value0 = 3
        -&gt; \G
    *************************** 1. row ***************************
               id: 1
      select_type: SIMPLE
            table: test
             type: ALL
    possible_keys: value0
              key: NULL
          key_len: NULL
              ref: NULL
             rows: 6
            Extra: Using where
    1 row in set (0.00 sec)
    </pre> <p>See bug: https://rt.cpan.org/Ticket/Display.html?id=43822</p> <p>&quot;mysql_bind_type_guessing&quot; can be turned on via</p>  <pre> - through DSN
  my $dbh= DBI-&gt;connect('DBI:mysql:test', 'username', 'pass',
  { mysql_bind_type_guessing =&gt; 1})
  - OR after handle creation
  $dbh-&gt;{mysql_bind_type_guessing} = 1;
    </pre> </dd> 
<dt>mysql_bind_comment_placeholders</dt> 
<dd>This attribute causes the driver (emulated prepare statements) will cause any placeholders in comments to be bound. This is not correct prepared statement behavior, but some developers have come to depend on this behavior, so I have made it available in 4.015</dd> 
<dt>mysql_no_autocommit_cmd</dt> 
<dd>This attribute causes the driver to not issue 'set autocommit' either through explicit or using <b>mysql_autocommit()</b>. This is particularly useful in the case of using MySQL Proxy. <p>See the bug report:</p> <p>https://rt.cpan.org/Public/Bug/Display.html?id=46308</p> <p>&quot;mysql_no_autocommit_cmd&quot; can be turned on when creating the database handle:</p>  <pre>  my $dbh = DBI-&gt;connect('DBI:mysql:test', 'username', 'pass',
  { mysql_no_autocommit_cmd =&gt; 1});
    </pre> <p>or using an existing database handle:</p>  <pre>  $dbh-&gt;{mysql_no_autocommit_cmd} = 1;
    </pre> </dd> 
<dt>ping</dt> 
<dd>This can be used to send a ping to the server.  <pre>  $rc = $dbh-&gt;ping();
    </pre> </dd>
</dl> <h2>STATEMENT HANDLES</h2>
<p>The statement handles of DBD::mysql support a number of attributes. You access these by using, for example,</p>

<pre>  my $numFields = $sth-&gt;{NUM_OF_FIELDS};
</pre>
<p>Note, that most attributes are valid only after a successful <i>execute</i>. An &quot;undef&quot; value will returned otherwise. The most important exception is the &quot;mysql_use_result&quot; attribute, which forces the driver to use mysql_use_result rather than mysql_store_result. The former is faster and less memory consuming, but tends to block other processes. (That's why mysql_store_result is the default.)</p>
<p>To set the &quot;mysql_use_result&quot; attribute, use either of the following:</p>

<pre>  my $sth = $dbh-&gt;prepare(&quot;QUERY&quot;, { mysql_use_result =&gt; 1});
</pre>
<p>or</p>

<pre>  my $sth = $dbh-&gt;prepare($sql);
  $sth-&gt;{mysql_use_result} = 1;
</pre>
<p>Column dependent attributes, for example <i>NAME</i>, the column names, are returned as a reference to an array. The array indices are corresponding to the indices of the arrays returned by <i>fetchrow</i> and similar methods. For example the following code will print a header of table names together with all rows:</p>

<pre>  my $sth = $dbh-&gt;prepare(&quot;SELECT * FROM $table&quot;) ||
    die &quot;Error:&quot; . $dbh-&gt;errstr . &quot;\n&quot;;
  $sth-&gt;execute ||  die &quot;Error:&quot; . $sth-&gt;errstr . &quot;\n&quot;;
  my $names = $sth-&gt;{NAME};
  my $numFields = $sth-&gt;{'NUM_OF_FIELDS'} - 1;
  for my $i ( 0..$numFields ) {
      printf(&quot;%s%s&quot;, $i ? &quot;,&quot; : &quot;&quot;, $$names[$i]);
  }
  print &quot;\n&quot;;
  while (my $ref = $sth-&gt;fetchrow_arrayref) {
      for my $i ( 0..$numFields ) {
      printf(&quot;%s%s&quot;, $i ? &quot;,&quot; : &quot;&quot;, $$ref[$i]);
      }
      print &quot;\n&quot;;
  }
</pre>
<p>For portable applications you should restrict yourself to attributes with capitalized or mixed case names. Lower case attribute names are private to DBD::mysql. The attribute list includes:</p>
<dl> 
<dt>ChopBlanks</dt> 
<dd>this attribute determines whether a <i>fetchrow</i> will chop preceding and trailing blanks off the column values. Chopping blanks does not have impact on the <i>max_length</i> attribute.</dd> 
<dt>mysql_gtids</dt> 
<dd>Returns GTID(s) if GTID session tracking is ensabled in the server via session_track_gtids.</dd> 
<dt>mysql_insertid</dt> 
<dd>If the statement you executed performs an INSERT, and there is an AUTO_INCREMENT column in the table you inserted in, this attribute holds the value stored into the AUTO_INCREMENT column, if that value is automatically generated, by storing NULL or 0 or was specified as an explicit value. <p>Typically, you'd access the value via $sth-&gt;{mysql_insertid}. The value can also be accessed via $dbh-&gt;{mysql_insertid} but this can easily produce incorrect results in case one database handle is shared.</p> </dd> 
<dt>mysql_is_blob</dt> 
<dd>Reference to an array of boolean values; TRUE indicates, that the respective column is a blob. This attribute is valid for MySQL only.</dd> 
<dt>mysql_is_key</dt> 
<dd>Reference to an array of boolean values; TRUE indicates, that the respective column is a key. This is valid for MySQL only.</dd> 
<dt>mysql_is_num</dt> 
<dd>Reference to an array of boolean values; TRUE indicates, that the respective column contains numeric values.</dd> 
<dt>mysql_is_pri_key</dt> 
<dd>Reference to an array of boolean values; TRUE indicates, that the respective column is a primary key.</dd> 
<dt>mysql_is_auto_increment</dt> 
<dd>Reference to an array of boolean values; TRUE indicates that the respective column is an AUTO_INCREMENT column. This is only valid for MySQL.</dd> 
<dt>mysql_length</dt> 
 
<dt>mysql_max_length</dt> 
<dd>A reference to an array of maximum column sizes. The <i>max_length</i> is the maximum physically present in the result table, <i>length</i> gives the theoretically possible maximum. <i>max_length</i> is valid for MySQL only.</dd> 
<dt>NAME</dt> 
<dd>A reference to an array of column names.</dd> 
<dt>NULLABLE</dt> 
<dd>A reference to an array of boolean values; TRUE indicates that this column may contain NULL's.</dd> 
<dt>NUM_OF_FIELDS</dt> 
<dd>Number of fields returned by a <i>SELECT</i> or <i>LISTFIELDS</i> statement. You may use this for checking whether a statement returned a result: A zero value indicates a non-SELECT statement like <i>INSERT</i>, <i>DELETE</i> or <i>UPDATE</i>.</dd> 
<dt>mysql_table</dt> 
<dd>A reference to an array of table names, useful in a <i>JOIN</i> result.</dd> 
<dt>TYPE</dt> 
<dd>A reference to an array of column types. The engine's native column types are mapped to portable types like <b>DBI::SQL_INTEGER()</b> or <b>DBI::SQL_VARCHAR()</b>, as good as possible. Not all native types have a meaningful equivalent, for example DBD::mysql::FIELD_TYPE_INTERVAL is mapped to <b>DBI::SQL_VARCHAR()</b>. If you need the native column types, use <i>mysql_type</i>. See below.</dd> 
<dt>mysql_type</dt> 
<dd>A reference to an array of MySQL's native column types, for example <b>DBD::mysql::FIELD_TYPE_SHORT()</b> or <b>DBD::mysql::FIELD_TYPE_STRING()</b>. Use the <i>TYPE</i> attribute, if you want portable types like <b>DBI::SQL_SMALLINT()</b> or <b>DBI::SQL_VARCHAR()</b>.</dd> 
<dt>mysql_type_name</dt> 
<dd>Similar to mysql, but type names and not numbers are returned. Whenever possible, the ANSI SQL name is preferred.</dd> 
<dt>mysql_warning_count</dt> 
<dd>The number of warnings generated during execution of the SQL statement. This attribute is available on both statement handles and database handles.</dd>
</dl> <h2>TRANSACTION SUPPORT</h2>
<p>The transaction support works as follows:</p>
<ul> <li>By default AutoCommit mode is on, following the DBI specifications.</li> <li>If you execute  <pre>  $dbh-&gt;{AutoCommit} = 0;
    </pre> <p>or</p>  <pre>  $dbh-&gt;{AutoCommit} = 1;
    </pre> <p>then the driver will set the MySQL server variable autocommit to 0 or 1, respectively. Switching from 0 to 1 will also issue a COMMIT, following the DBI specifications.</p> </li> <li>The methods  <pre>    $dbh-&gt;rollback();
    $dbh-&gt;commit();
    </pre> <p>will issue the commands ROLLBACK and COMMIT, respectively. A ROLLBACK will also be issued if AutoCommit mode is off and the database handles DESTROY method is called. Again, this is following the DBI specifications.</p> </li>
</ul>
<p>Given the above, you should note the following:</p>
<ul> <li>You should never change the server variable autocommit manually, unless you are ignoring DBI's transaction support.</li> <li>Switching AutoCommit mode from on to off or vice versa may fail. You should always check for errors when changing AutoCommit mode. The suggested way of doing so is using the DBI flag RaiseError. If you don't like RaiseError, you have to use code like the following:  <pre>  $dbh-&gt;{AutoCommit} = 0;
  if ($dbh-&gt;{AutoCommit}) {
    # An error occurred!
  }
    </pre> </li> <li>If you detect an error while changing the AutoCommit mode, you should no longer use the database handle. In other words, you should disconnect and reconnect again, because the transaction mode is unpredictable. Alternatively you may verify the transaction mode by checking the value of the server variable autocommit. However, such behaviour isn't portable.</li> <li>DBD::mysql has a &quot;reconnect&quot; feature that handles the so-called MySQL &quot;morning bug&quot;: If the server has disconnected, most probably due to a timeout, then by default the driver will reconnect and attempt to execute the same SQL statement again. However, this behaviour is disabled when AutoCommit is off: Otherwise the transaction state would be completely unpredictable after a reconnect.</li> <li>The &quot;reconnect&quot; feature of DBD::mysql can be toggled by using the mysql_auto_reconnect attribute. This behaviour should be turned off in code that uses LOCK TABLE because if the database server time out and DBD::mysql reconnect, table locks will be lost without any indication of such loss.</li>
</ul> <h2>MULTIPLE RESULT SETS</h2>
<p>DBD::mysql supports multiple result sets, thanks to Guy Harrison!</p>
<p>The basic usage of multiple result sets is</p>

<pre>  do
  {
    while (@row = $sth-&gt;fetchrow_array())
    {
      do stuff;
    }
  } while ($sth-&gt;more_results)
</pre>
<p>An example would be:</p>

<pre>  $dbh-&gt;do(&quot;drop procedure if exists someproc&quot;) or print $DBI::errstr;
  $dbh-&gt;do(&quot;create procedure someproc() deterministic
   begin
   declare a,b,c,d int;
   set a=1;
   set b=2;
   set c=3;
   set d=4;
   select a, b, c, d;
   select d, c, b, a;
   select b, a, c, d;
   select c, b, d, a;
  end&quot;) or print $DBI::errstr;
  $sth=$dbh-&gt;prepare('call someproc()') ||
  die $DBI::err.&quot;: &quot;.$DBI::errstr;
  $sth-&gt;execute || die DBI::err.&quot;: &quot;.$DBI::errstr; $rowset=0;
  do {
    print &quot;\nRowset &quot;.++$i.&quot;\n---------------------------------------\n\n&quot;;
    foreach $colno (0..$sth-&gt;{NUM_OF_FIELDS}-1) {
      print $sth-&gt;{NAME}-&gt;[$colno].&quot;\t&quot;;
    }
    print &quot;\n&quot;;
    while (@row= $sth-&gt;fetchrow_array())  {
      foreach $field (0..$#row) {
        print $row[$field].&quot;\t&quot;;
      }
      print &quot;\n&quot;;
    }
  } until (!$sth-&gt;more_results)
</pre> <h3>Issues with multiple result sets</h3>
<p>Please be aware there could be issues if your result sets are &quot;jagged&quot;, meaning the number of columns of your results vary. Varying numbers of columns could result in your script crashing.</p> <h2>MULTITHREADING</h2>
<p>The multithreading capabilities of DBD::mysql depend completely on the underlying C libraries. The modules are working with handle data only, no global variables are accessed or (to the best of my knowledge) thread unsafe functions are called. Thus DBD::mysql is believed to be completely thread safe, if the C libraries are thread safe and you don't share handles among threads.</p>
<p>The obvious question is: Are the C libraries thread safe? In the case of MySQL the answer is yes, since MySQL 5.5 it is.</p> <h2>ASYNCHRONOUS QUERIES</h2>
<p>You can make a single asynchronous query per MySQL connection; this allows you to submit a long-running query to the server and have an event loop inform you when it's ready. An asynchronous query is started by either setting the 'async' attribute to a true value in the &quot;do&quot; in DBI method, or in the &quot;prepare&quot; in DBI method. Statements created with 'async' set to true in prepare always run their queries asynchronously when &quot;execute&quot; in DBI is called. The driver also offers three additional methods: &quot;mysql_async_result&quot;, &quot;mysql_async_ready&quot;, and &quot;mysql_fd&quot;. &quot;mysql_async_result&quot; returns what do or execute would have; that is, the number of rows affected. &quot;mysql_async_ready&quot; returns true if &quot;mysql_async_result&quot; will not block, and zero otherwise. They both return &quot;undef&quot; if that handle was not created with 'async' set to true or if an asynchronous query was not started yet. &quot;mysql_fd&quot; returns the file descriptor number for the MySQL connection; you can use this in an event loop.</p>
<p>Here's an example of how to use the asynchronous query interface:</p>

<pre>  use feature 'say';
  $dbh-&gt;do('SELECT SLEEP(10)', { async =&gt; 1 });
  until($dbh-&gt;mysql_async_ready) {
    say 'not ready yet!';
    sleep 1;
  }
  my $rows = $dbh-&gt;mysql_async_result;
</pre> <h2>INSTALLATION</h2>
<p>See DBD::mysql::INSTALL.</p> <h2>AUTHORS</h2>
<p>Originally, there was a non-DBI driver, Mysql, which was much like PHP drivers such as mysql and mysqli. The <b>Mysql</b> module was originally written by Andreas König &lt;koenig@kulturbox.de&gt; who still, to this day, contributes patches to DBD::mysql. An emulated version of Mysql was provided to DBD::mysql from Jochen Wiedmann, but eventually deprecated as it was another bundle of code to maintain.</p>
<p>The first incarnation of DBD::mysql was developed by Alligator Descartes, who was also aided and abetted by Gary Shea, Andreas König and Tim Bunce.</p>
<p>The current incarnation of <b>DBD::mysql</b> was written by Jochen Wiedmann, then numerous changes and bug-fixes were added by Rudy Lippan. Next, prepared statement support was added by Patrick Galbraith and Alexy Stroganov (who also solely added embedded server support).</p>
<p>For the past nine years DBD::mysql has been maintained by Patrick Galbraith (<i>patg@patg.net</i>), and recently with the great help of Michiel Beijen (<i>michiel.beijen@gmail.com</i>), along with the entire community of Perl developers who keep sending patches to help continue improving DBD::mysql</p> <h2>CONTRIBUTIONS</h2>
<p>Anyone who desires to contribute to this project is encouraged to do so. Currently, the source code for this project can be found at Github:</p>
<p>&lt;https://github.com/perl5-dbi/DBD-mysql/&gt;</p>
<p>Either fork this repository and produce a branch with your changeset that the maintainer can merge to his tree, or create a diff with git. The maintainer is more than glad to take contributions from the community as many features and fixes from DBD::mysql have come from the community.</p> <h2>COPYRIGHT</h2>
<p>This module is</p>
<ul> <li>Large Portions Copyright (c) 2004-2013 Patrick Galbraith</li> <li>Large Portions Copyright (c) 2004-2006 Alexey Stroganov</li> <li>Large Portions Copyright (c) 2003-2005 Rudolf Lippan</li> <li>Large Portions Copyright (c) 1997-2003 Jochen Wiedmann, with code portions</li> <li>Copyright (c)1994-1997 their original authors</li>
</ul> <h2>LICENSE</h2>
<p>This module is released under the same license as Perl itself. See &lt;http://www.perl.com/perl/misc/Artistic.html&gt; for details.</p> <h2>MAILING LIST SUPPORT</h2>
<p>This module is maintained and supported on a mailing list, dbi-users.</p>
<p>To subscribe to this list, send an email to</p>
<p>dbi-users-subscribe@perl.org</p>
<p>Mailing list archives are at</p>
<p>&lt;http://groups.google.com/group/perl.dbi.users?hl=en&amp;lr=&gt;</p> <h2>ADDITIONAL DBI INFORMATION</h2>
<p>Additional information on the DBI project can be found on the World Wide Web at the following URL:</p>
<p>&lt;http://dbi.perl.org&gt;</p>
<p>where documentation, pointers to the mailing lists and mailing list archives and pointers to the most current versions of the modules can be used.</p>
<p>Information on the DBI interface itself can be gained by typing:</p>

<pre>    perldoc DBI
</pre>
<p>Information on DBD::mysql specifically can be gained by typing:</p>

<pre>    perldoc DBD::mysql
</pre>
<p>(this will display the document you're currently reading)</p> <h2>BUG REPORTING, ENHANCEMENT/FEATURE REQUESTS</h2>
<p>Please report bugs, including all the information needed such as DBD::mysql version, MySQL version, OS type/version, etc to this link:</p>
<p>&lt;https://rt.cpan.org/Dist/Display.html?Name=DBD-mysql&gt;</p>
<p>Note: until recently, MySQL/Sun/Oracle responded to bugs and assisted in fixing bugs which many thanks should be given for their help! This driver is outside the realm of the numerous components they support, and the maintainer and community solely support DBD::mysql</p>
