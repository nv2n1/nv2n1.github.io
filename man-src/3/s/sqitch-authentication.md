---
title: "sqitch-authentication(3)"
name: "sqitch-authentication"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-authentication/"
description: "sqitch-authentication – Guide to using database authentication credentials with Sqitch"
---

<p>sqitch-authentication - Guide to using database authentication credentials with Sqitch</p> <h2>Description</h2>
<p>For database engines that require authentication, Sqitch supports a number of credential-specification options, and searches for them in a specific sequence. These searches are performed in two parts: a search for a username and a search for a password.</p> <h2>Usernames</h2>
<p>Sqitch searches for usernames sequentially, using the first value it finds. Any of these approaches may be used to specify a username, in this order:</p>
<dl> 
<dt>1. In the $SQITCH_USERNAME environment variable</dt> 
 
<dt>2. Via the &quot;--db-username&quot; option</dt> 
 
<dt>3. In the deploy target URI; this is the preferred option</dt> 
 
<dt>4. In an engine-specific environment variable or configuration</dt> 

</dl>
<p>Naturally, this last option varies by database engine. The details are as follows:</p>
<dl> 
<dt>PostgreSQL, YugabyteDB, CockroachDB</dt> 
<dd>The Postgres, Yugabyte, and Cockroach engines use the &quot;PGUSER&quot; environment variable, if set. Otherwise, it uses the system username.</dd> 
<dt>MySQL</dt> 
<dd>For MySQL, if the MySQL::Config module is installed, usernames and passwords can be specified in the <i>/etc/my.cnf</i> and <i>~/.my.cnf</i> files &lt;https://dev.mysql.com/doc/refman/5.7/en/password-security-user.html&gt;. These files must limit access only to the current user (0600). Sqitch will look for a username and password under the &quot;[client]&quot; and &quot;[mysql]&quot; sections, in that order.</dd> 
<dt>Oracle</dt> 
<dd>Oracle provides no default to search for a username.</dd> 
<dt>Vertica</dt> 
<dd>The Vertica engine uses the &quot;VSQL_USER&quot; environment variable, if set. Otherwise, it uses the system username.</dd> 
<dt>Firebird</dt> 
<dd>The Firebird engine uses the &quot;ISC_USER&quot; environment variable, if set.</dd> 
<dt>Exasol</dt> 
<dd>Exasol provides no default to search for a username.</dd> 
<dt>Snowflake</dt> 
<dd>The Snowflake engine uses the &quot;SNOWSQL_USER&quot; environment variable, if set. Next, it looks in the <i>~/.snowsql/config</i> file &lt;https://docs.snowflake.com/en/user-guide/snowsql-start.html#snowsql-config-file&gt; and use the default &quot;connections.username&quot; value. Otherwise, it uses the system username.</dd> 
<dt>ClickHouse</dt> 
<dd>The ClickHouse engine uses the &quot;CLICKHOUSE_USER&quot; environment variable, if set.</dd>
</dl> <h2>Passwords</h2>
<p>You may have noticed that Sqitch has no &quot;--password&quot; option. This is intentional. It's generally not a great idea to specify a password on the command-line: from there, it gets logged to your command history and is easy to extract by anyone with access to your system. So you might wonder how to specify passwords so that Sqitch an successfully deploy to databases that require passwords. There are four approaches, in order from most- to least-recommended:</p>
<dl> 
<dt>1. Avoid using a password at all</dt> 
 
<dt>2. Use a database engine-specific password file</dt> 
 
<dt>3. Use the $SQITCH_PASSWORD environment variable</dt> 
 
<dt>4. Include the password in the deploy target URI</dt> 

</dl>
<p>Each is covered in detail in the sections below.</p> <h3>Don't use Passwords</h3>
<p>Of course, the best way to protect your passwords is not to use them at all. If your database engine is able to do passwordless authentication, it's worth taking the time to make it work, especially on your production database systems. Some examples:</p>
<dl> 
<dt>PostgreSQL</dt> 
<dd>PostgreSQL supports a number of authentication methods &lt;https://www.postgresql.org/docs/current/static/auth-methods.html&gt;, including the passwordless SSL certificate &lt;https://www.postgresql.org/docs/current/static/auth-methods.html#AUTH-CERT&gt;, GSSAPI &lt;https://www.postgresql.org/docs/current/static/auth-methods.html#GSSAPI-AUTH&gt;, and, for local connections, peer authentication &lt;https://www.postgresql.org/docs/current/static/auth-methods.html#AUTH-PEER&gt;.</dd> 
<dt>MySQL</dt> 
<dd>MySQL supports a number of authentication methods &lt;https://dev.mysql.com/doc/internals/en/authentication-method.html&gt;, plus SSL authentication &lt;https://dev.mysql.com/doc/internals/en/ssl.html&gt;.</dd> 
<dt>Oracle</dt> 
<dd>Oracle supports a number of authentication methods &lt;https://docs.oracle.com/cd/B19306_01/network.102/b14266/authmeth.htm#BABCGGEB&gt;, including SSL authentication &lt;https://docs.oracle.com/cd/B19306_01/network.102/b14266/authmeth.htm#i1009722&gt;, third-party authentication &lt;https://docs.oracle.com/cd/B19306_01/network.102/b14266/authmeth.htm#i1009853&gt;, and, for local connections, OS authentication &lt;https://docs.oracle.com/cd/B19306_01/network.102/b14266/authmeth.htm#i1007520&gt;.</dd> 
<dt>Vertica</dt> 
<dd>Vertica supports a number of authentication methods &lt;https://my.vertica.com/docs/7.1.x/HTML/index.htm#Authoring/AdministratorsGuide/Security/ClientAuth/SupportedClientAuthenticationMethods.htm&gt; including the passwordless TLS authentication &lt;https://my.vertica.com/docs/7.1.x/HTML/index.htm#Authoring/AdministratorsGuide/Security/ClientAuth/ConfiguringTLSAuthentication.htm&gt;, GSS authentication &lt;https://my.vertica.com/docs/7.1.x/HTML/index.htm#Authoring/AdministratorsGuide/Security/ClientAuth/Kerberos/ImplementingKerberosAuthentication.htm&gt;, and, for local connections, ident authentication &lt;https://my.vertica.com/docs/7.1.x/HTML/index.htm#Authoring/AdministratorsGuide/Security/ClientAuth/ConfiguringIdentAuthentication.htm&gt;.</dd> 
<dt>Firebird</dt> 
<dd>Firebird supports passwordless authentication only via trusted authentication &lt;https://www.firebirdsql.org/manual/qsg2-config.html&gt; for local connections.</dd> 
<dt>Exasol</dt> 
<dd>Exasol doesn't seem to support password-less authentication at this time, though there is support for Authentication using OpenID &lt;https://docs.exasol.com/sql/create_user.htm#Authenti4&gt;. To use it with Sqitch, include &quot;AUTHMETHOD=refreshtoken&quot; in the target URI query string, e.g.,  <pre>  db:exasol://sys:exasol@localhost:8563/?Driver=Exasol&amp;AUTHMETHOD=refreshtoken
    </pre> </dd> 
<dt>Snowflake</dt> 
<dd>Snowflake does not support password-less authentication, but does support key-pair authentication. Follow the instructions &lt;https://docs.snowflake.com/en/user-guide/key-pair-auth&gt; to create a key pair, then set the &quot;private_key_path&quot; in the <i>~/.snowsql/config</i> to point to the private key file:  <pre>  private_key_path = &quot;&lt;path&gt;/rsa_key.p8&quot;
    </pre> <p>To connect, set the $SNOWSQL_PRIVATE_KEY_PASSPHRASE environment variable to the passphrase for the private key, and add these parameters under the configuration for your DSN in <i>/etc/odbc.ini</i> or <i>~/.odbc.ini</i>:</p>  <pre>  [sqitch]
  AUTHENTICATOR     = SNOWFLAKE_JWT
  UID               = &lt;username&gt;
  PRIV_KEY_FILE     = &lt;path&gt;/rsa_key.p8
  PRIV_KEY_FILE_PWD = &lt;password&gt;
    </pre> <p>Then connect using the named DSN via the &quot;DSN&quot; query parameter:</p>  <pre>  db:snowflake://movera@example.snowflakecomputing.com/flipr?warehouse=compute_wh;DSN=sqitch
    </pre> <p>Or add the ODBC parameters directly to the query part of your connection URI (although it's safer to put &quot;priv_key_file_pwd&quot; in <i>odbc.ini</i>):</p> </dd>
</dl> <ul> <li>&quot;authenticator=SNOWFLAKE_JWT&quot;</li> <li>&quot;uid=$username&quot;</li> <li>&quot;priv_key_file=path/to/privatekey.p8&quot;</li> <li>&quot;priv_key_file_pwd=$private_key_password&quot;</li>
</ul> <p>For example:</p>

<pre>  db:snowflake://movera@example.snowflakecomputing.com/flipr?Driver=Snowflake;warehouse=sqitch;authenticator=SNOWFLAKE_JWT;uid=movera;priv_key_file=path/to/privatekey.p8;priv_key_file_pwd=s0up3rs3cre7
</pre>
<p>Sadly, both the &quot;SNOWSQL_PRIVATE_KEY_PASSPHRASE&quot; environment variable and the &quot;priv_key_file_pwd&quot; ODBC parameter must be set, as Sqitch uses ODBC to maintain its registry and SnowSQL to execute change scripts.</p> <dl> 
<dt>ClickHouse</dt> 
<dd>ClickHouse does not support password-less authentication, but does support TLS Client authentication. Sqitch reads the &quot;$.openSSL.client&quot; section of the &quot;Client configuration|https://clickhouse.com/docs/interfaces/cli#connection-credentials&quot; to also configure is ODBC connection. For example, given this config:  <pre>   &lt;config&gt;
    &lt;openSSL&gt;
      &lt;client&gt;
        &lt;certificateFile&gt;my_cert_name.crt&lt;/certificateFile&gt;
        &lt;privateKeyFile&gt;my_cert_name.key&lt;/privateKeyFile&gt;
      &lt;/client&gt;
    &lt;/openSSL&gt;
  &lt;/config&gt;
    </pre> <p>It maps the configuration parameters to the &quot;ODBC parameters https://github.com/clickHouse/clickhouse-odbc?tab=readme-ov-file#configuration&quot; as follows:</p> </dd>
</dl> <dl> 
<dt>&quot;privateKeyFile&quot;: &quot;PrivateKeyFile&quot;</dt> 
<dd>Path to private key file. Raises an error if both are set and not the same value.</dd> 
<dt>&quot;certificateFile&quot;: &quot;CertificateFile&quot;</dt> 
<dd>Path to certificate file. Raises an error if both are set and not the same value.</dd> 
<dt>&quot;caConfig&quot;: &quot;CALocation&quot;</dt> 
<dd>Path to the file or directory containing the CA/root certificates. Raises an error if both are set and not the same value.</dd> 
<dt>&quot;secure&quot;, &quot;port&quot;, &quot;host&quot;, &quot;verificationMode&quot;: &quot;SSLMode&quot;</dt> 
<dd>Sets the ODBC &quot;SSLMode&quot; parameter to &quot;require&quot; when the &quot;secure&quot; parameter from the configuration file is true or the port is 9440, or the host name from the configuration file or the target ends in &quot;.clickhouse.cloud&quot;. If none of those are true but &quot;verificationMode&quot; is set, set the &quot;SSLMode&quot; query parameters as follows:  <pre>   verificationMode | SSLMode
  ------------------|-----------
   none             | [not set]
   relaxed          | allow
   strict           | require
   once             | require
    </pre> </dd>
</dl> <p>Unfortunately, these parameters cannot currently be specified exclusively via ODBC parameters, because the client lacks options or environment variables to match. It's best for now to omit them from target URIs and rely only on the client configuration.</p> <h3>Use a Password File</h3>
<p>If you must use password authentication with your database server, you may be able to use a protected password file. This is file with access limited only to the current user that the server client library can read in. As such, the format is specified by the database vendor, and not all database servers offer the feature. Here's how the database engines supported by Sqitch shake out:</p>
<dl> 
<dt>PostgreSQL, YugabyteDB, CockroachDB</dt> 
<dd>PostgreSQL, YugabyteDB, and CockroachDB will use a <i>.pgpass</i> file &lt;https://www.postgresql.org/docs/current/static/libpq-pgpass.html&gt; in the user's home directory to or referenced by the $PGPASSFILE environment variable. This file must limit access only to the current user (0600) and contains lines specify authentication rules as follows:  <pre>  hostname:port:database:username:password
    </pre> </dd> 
<dt>MySQL</dt> 
<dd>For MySQL, if the MySQL::Config module is installed, usernames and passwords can be specified in the <i>/etc/my.cnf</i> and <i>~/.my.cnf</i> files &lt;https://dev.mysql.com/doc/refman/5.7/en/password-security-user.html&gt;. These files must limit access only to the current user (0600). Sqitch will look for a username and password under the &quot;[client]&quot; and &quot;[mysql]&quot; sections, in that order.</dd> 
<dt>Oracle</dt> 
<dd>Oracle supports password file &lt;https://docs.oracle.com/cd/B28359_01/server.111/b28310/dba007.htm#ADMIN10241&gt; created with the &quot;ORAPWD&quot; utility to authenticate &quot;SYSDBA&quot; and &quot;SYSOPER&quot; users, but <b>Sqitch is unable to take advantage of this functionality.</b> Neither can one embed a username and password &lt;https://stackoverflow.com/q/7183513/79202&gt; into a <i>tnsnames.ora</i> &lt;https://docs.oracle.com/cd/B28359_01/network.111/b28317/tnsnames.htm#NETRF007&gt; file.</dd> 
<dt>Vertica</dt> 
<dd>Vertica does not currently support a password file.</dd> 
<dt>Firebird</dt> 
<dd>Firebird does not currently support a password file.</dd> 
<dt>Exasol</dt> 
<dd>Exasol allows configuring connection profiles for the 'exaplus' client:  <pre>  &gt; exaplus -u sys -p exasol -c localhost:8563 -wp flipr_test
  EXAplus 6.0.4 (c) EXASOL AG
  Profile flipr_test is saved.
  &gt; exaplus -profile flipr_test -q -sql &quot;select current_timestamp;&quot;
  CURRENT_TIMESTAMP
  --------------------------
  2017-11-02 13:35:48.360000
    </pre> <p>These profiles are stored in <i>~/.exasol/profiles.xml</i>, readable only to the user by default. See the documentation &lt;https://www.exasol.com/portal/display/DOC/Database+User+Manual&gt; for more information on connection profiles, specifically the EXAplus section in the chapter on &quot;Clients and interfaces&quot;.</p> <p>For ODBC connections from Sqitch, we can use connection settings in <i>~/.odbc.ini</i>:</p>  <pre>  [flipr_test]
  DRIVER = Exasol
  EXAHOST = localhost:8563
  EXAUID = sys
  EXAPWD = exasol
  AUTHMETHOD = refreshtoken
    </pre> <p>When combining the above, Sqitch doesn't need to know any credentials; they are stored somewhat safely in <i>~/.exasol/profiles.xml</i> and <i>~/.odbc.ini</i>:</p>  <pre>  &gt; sqitch status db:exasol:flipr_test
  # On database db:exasol:flipr_test
  # Project:  flipr
  # ...
  #
  Nothing to deploy (up-to-date)
  &gt; sqitch rebase --onto '@HEAD^' -y db:exasol:flipr_test
  Reverting changes to hashtags @v1.0.0-dev2 from db:exasol:flipr_test
    - userflips .. ok
  Deploying changes to db:exasol:flipr_test
    + userflips .. ok
    </pre> </dd> 
<dt>Snowflake</dt> 
<dd>For Snowflake, Sqitch will read the <i>~/.snowsql/config</i> file &lt;https://docs.snowflake.com/en/user-guide/snowsql-start.html#snowsql-config-file&gt; and use the default connections settings; named connections are not supported. An example:  <pre>  [connections]
  accountname = myaccount.us-east-1
  warehousename = compute
  username = frank
  password = fistula postmark bag
  rolename = ACCOUNTADMIN
  dbname = reporting
    </pre> <p>The variables that Sqitch currently reads are:</p> </dd>
</dl> <dl> 
<dt>&quot;connections.accountname&quot;</dt> 
 
<dt>&quot;connections.username&quot;</dt> 
 
<dt>&quot;connections.password&quot;</dt> 
 
<dt>&quot;connections.rolename&quot;</dt> 
 
<dt>&quot;connections.region&quot; (Deprecated by Snowflake)</dt> 
 
<dt>&quot;connections.warehousename&quot;</dt> 
 
<dt>&quot;connections.dbname&quot;</dt> 

</dl> 
<dl> 
<dt>ClickHouse</dt> 
<dd>ClickHouse supports password configuration via its client configuration file &lt;https://clickhouse.com/docs/interfaces/cli#connection-credentials&gt;. Sqitch will read the &quot;host&quot;, &quot;port&quot;, &quot;database&quot;, and &quot;password&quot; parameters from either the root of the configuration file, as well as the &quot;secure&quot; and &quot;openSSL.client&quot; parameters, for example:  <pre>  &lt;config&gt;
    &lt;user&gt;username&lt;/user&gt;
    &lt;password&gt;password&lt;/password&gt;
    &lt;secure&gt;true&lt;/secure&gt;
    &lt;openSSL&gt;
      &lt;client&gt;
        &lt;caConfig&gt;/etc/ssl/cert.pem&lt;/caConfig&gt;
      &lt;/client&gt;
    &lt;/openSSL&gt;
  &lt;/config&gt;
    </pre> <p>All but the &quot;openSSL.client&quot; parameters may be set on a named connection basis, matched by the host name in the target URL (or the $CLICKHOUSE_HOSTNAME environment variable). All the parameters are the same except &quot;host&quot; becomes &quot;hostname&quot;. For example, to set parameters for the host &quot;click.house&quot;:</p>  <pre>  &lt;config&gt;
    &lt;connections_credentials&gt;
      &lt;connection&gt;
        &lt;name&gt;click.house&lt;/name&gt;
        &lt;hostname&gt;clickhouse.example.com&lt;/hostname&gt;
        &lt;port&gt;9440&lt;/port&gt;
        &lt;secure&gt;1&lt;/secure&gt;
        &lt;user&gt;default&lt;/user&gt;
        &lt;password&gt;password&lt;/password&gt;
      &lt;/connection&gt;
    &lt;/connections_credentials&gt;
  &lt;/config&gt;
    </pre> <p>Note that setting &quot;port&quot; to 9440 will implicitly set the ODBC port to 8443 unless it's explicitly set to something else.</p> </dd>
</dl> <h3>Use $SQITCH_PASSWORD</h3>
<p>The $SQITCH_PASSWORD environment variable can be used to specify the password for any supported database engine. However use of this environment variable is not recommended for security reasons, as some operating systems allow non-root users to see process environment variables via &quot;ps&quot;.</p>
<p>The behavior of $SQITCH_PASSWORD is consistent across all supported engines, as is the complementary $SQITCH_USERNAME environment variable. Some database engines support their own password environment variables, which you may wish to use instead. However, their behaviors may not be consistent:</p>
<dl> 
<dt>PostgreSQL, YugabyteDB, CockroachDB</dt> 
<dd>$PGPASSWORD</dd> 
<dt>MySQL</dt> 
<dd>$MYSQL_PWD</dd> 
<dt>Vertica</dt> 
<dd>$VSQL_PASSWORD</dd> 
<dt>Firebird</dt> 
<dd>$ISC_PASSWORD</dd> 
<dt>Snowflake</dt> 
<dd>$SNOWSQL_PWD</dd> 
<dt>ClickHouse</dt> 
<dd>$CLICKHOUSE_PASSWORD</dd>
</dl> <h3>Use Target URIs</h3>
<p>Passwords may also be specified in target URIs. This is not generally recommended, since such URIs are either specified via the command-line (and therefore visible in &quot;ps&quot; and your shell history) or stored in the configuration, the project instance of which is generally pushed to your source code repository. But it's provided here as an absolute last resort (and because web URLs support it, though it's heavily frowned upon there, too).</p>
<p>Such URIs can either be specified on the command-line:</p>

<pre>  sqitch deploy db:pg://fred:s3cr3t@db.example.com/widgets
</pre>
<p>Or stored as named targets in the project configuration file:</p>

<pre>  sqitch target add wigets db:pg://fred:s3cr3t@db.example.com/widgets
</pre>
<p>After which the target is available by its name:</p>

<pre>  sqitch deploy widgets
</pre>
<p>See sqitch-targets and &quot;sqitch-configuration&quot; for details on target configuration.</p> <h2>See Also</h2>
<ul> <li>sqitch-environment</li> <li>sqitch-configuration</li> <li>sqitch-target</li>
</ul> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
