---
title: "mysql_table(5)"
name: "mysql_table"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mysql_table/"
description: "mysql_table – Postfix MySQL/MariaDB client configuration"
---

<p>mysql_table – Postfix MySQL/MariaDB client configuration</p> <h2>SYNOPSIS</h2>
<pre><code>postmap -q "string" mysql:/etc/postfix/filename
postmap -q - mysql:/etc/postfix/filename &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The Postfix mail system uses optional tables for address rewriting or mail routing. These tables are usually in <b>lmdb:</b>, <b>cdb:</b>, <b>hash:</b>, or <b>dbm:</b> format.</p>
<p>Alternatively, lookup tables can be specified as MySQL databases. To find out what types of lookup tables your Postfix system supports use the &quot;<b>postconf -m</b>&quot; command.</p>
<p>In order to use MySQL lookups, define a MySQL source as a lookup table in main.cf, for example:</p>
<pre>    alias_maps = mysql:/etc/postfix/mysql-aliases.cf</pre>
<p>The file /etc/postfix/mysql-aliases.cf has the same format as the Postfix main.cf file, and can specify the parameters described below.</p>
<p>Even though the component name is 'mysql' in Postfix, MariaDB/MySQL client and servers can be used interchangeably as the functionality Postfix relies on is available in both. However, their code bases may still diverge in the future.</p> <h2>LIST MEMBERSHIP</h2>
<pre></pre>
<p>When using SQL to store lists such as $mynetworks, $mydestination, $relay_domains, $local_recipient_maps, etc., it is important to understand that the table must store each list member as a separate key. The table lookup verifies the *existence* of the key. See &quot;Postfix lists versus tables&quot; in the DATABASE_README document for a discussion.</p>
<p>Do NOT create tables that return the full list of domains in $mydestination or $relay_domains etc., or IP addresses in $mynetworks.</p>
<p>DO create tables with each matching item as a key and with an arbitrary value. With SQL databases it is not uncommon to return the key itself or a constant value.</p> <h2>MYSQL PARAMETERS</h2>
<pre></pre>
<dl> 
<dt><b>hosts</b></dt> 
<dd>The hosts that Postfix will try to connect to and query from. Specify <i>unix:</i> for UNIX domain sockets, <i>inet:</i> for TCP connections (default). Examples: <pre>    hosts = inet:host1.some.domain inet:host2.some.domain:port
    hosts = host1.some.domain host2.some.domain:port
    hosts = unix:/file/name</pre> <p>The hosts are tried in random order, with all connections over UNIX domain sockets being tried before those over TCP. The connections are automatically closed after being idle for about 1 minute, and are re-opened as necessary. Postfix versions 2.0 and earlier do not randomize the host order.</p> <p>NOTE: if you specify localhost as a hostname (even if you prefix it with <i>inet:</i>), MySQL will connect to the default UNIX domain socket. In order to instruct MySQL to connect to localhost over TCP you have to specify</p> <pre>    hosts = 127.0.0.1</pre> <p>NOTE: if the <b>hosts</b> setting specifies only one server, this client assumes that the target is a load balancer and will reconnect immediately after a single failure. With Postfix versions 3.9 and earlier, specify the same server twice.</p> </dd> 
<dt><b>user</b></dt> 
 
<dt><b>password</b></dt> 
<dd>The user name and password to log into the mysql server. Example: <pre>    user = someone
    password = some_password</pre> </dd> 
<dt><b>dbname</b></dt> 
<dd>The database name on the servers. Example: <pre>    dbname = customer_database</pre> </dd> 
<dt><b>charset (default: utf8mb4)</b></dt> 
<dd>The default MySQL client character set; this also implies the collation order. <p>This parameter is available with Postfix 3.9 and later. With earlier Postfix versions, the default was chosen by the MySQL implementation (<b>utf8mb4</b> as of MySQL 8.0, <b>latin1</b> historically).</p> </dd> 
<dt><b>idle_interval (default: 60)</b></dt> 
<dd>The number of seconds after which an idle database connection will be closed. <p>This feature is available in Postfix 3.9 and later.</p> </dd> 
<dt><b>retry_interval (default: 60)</b></dt> 
<dd>The number of seconds that a database connection will be skipped after an error. <p>NOTE: if the <b>hosts</b> setting specifies only one server, this client assumes that the target is a load balancer and will reconnect immediately after a single failure. With Postfix versions 3.9 and earlier, specify the same server twice.</p> <p>This feature is available in Postfix 3.9 and later.</p> </dd> 
<dt><b>query</b></dt> 
<dd>The SQL query template used to search the database, where <b>%s</b> is a substitute for the address Postfix is trying to resolve, e.g. <pre>    query = SELECT replacement FROM aliases WHERE mailbox = '%s'</pre> <p>By default, every query must return a result set (instead of storing its results in a table); with &quot;<b>require_result_set</b> <b>= no</b>&quot; (Postfix 3.2 and later), the absence of a result set is treated as &quot;not found&quot;.</p> <p>This parameter supports the following '%' expansions:</p> </dd>
</dl> <dl> 
<dt><b>%%</b></dt> 
<dd>This is replaced by a literal '%' character.</dd> 
<dt><b>%s</b></dt> 
<dd>This is replaced by the input key. SQL quoting is used to make sure that the input key does not add unexpected metacharacters.</dd> 
<dt><b>%u</b></dt> 
<dd>When the input key is an address of the form user@domain, <b>%u</b> is replaced by the SQL quoted local part of the address. Otherwise, <b>%u</b> is replaced by the entire search string. If the localpart is empty, the query is suppressed and returns no results.</dd> 
<dt><b>%d</b></dt> 
<dd>When the input key is an address of the form user@domain, <b>%d</b> is replaced by the SQL quoted domain part of the address. Otherwise, the query is suppressed and returns no results.</dd> 
<dt><b>%[SUD]</b></dt> 
<dd>The upper-case equivalents of the above expansions behave in the <b>query</b> parameter identically to their lower-case counter-parts. With the <b>result_format</b> parameter (see below), they expand the input key rather than the result value.</dd> 
<dt><b>%[1-9]</b></dt> 
<dd>The patterns %1, %2, ... %9 are replaced by the corresponding most significant component of the input key's domain. If the input key is <i>user@mail.example.com</i>, then %1 is <b>com</b>, %2 is <b>example</b> and %3 is <b>mail</b>. If the input key is unqualified or does not have enough domain components to satisfy all the specified patterns, the query is suppressed and returns no results.</dd>
</dl> <dl> 
 
<dd>The <b>domain</b> parameter described below limits the input keys to addresses in matching domains. When the <b>domain</b> parameter is non-empty, SQL queries for unqualified addresses or addresses in non-matching domains are suppressed and return no results. <p>This parameter is available with Postfix 2.2. In prior releases the SQL query was built from the separate parameters: <b>select_field</b>, <b>table</b>, <b>where_field</b> and <b>additional_conditions</b>. The mapping from the old parameters to the equivalent query is:</p>  <pre>    SELECT [<b>select_field</b>]
    FROM [<b>table</b>]
    WHERE [<b>where_field</b>] = '%s'
          [<b>additional_conditions</b>]</pre> <p>The '%s' in the <b>WHERE</b> clause expands to the escaped search string. With Postfix 2.2 these legacy parameters are used if the <b>query</b> parameter is not specified.</p> <p>NOTE: DO NOT put quotes around the query parameter.</p> </dd> 
<dt><b>result_format (default: </b><b>%s</b>)</dt> 
<dd>Format template applied to result attributes. Most commonly used to append (or prepend) text to the result. This parameter supports the following '%' expansions:</dd>
</dl> <dl> 
<dt><b>%%</b></dt> 
<dd>This is replaced by a literal '%' character.</dd> 
<dt><b>%s</b></dt> 
<dd>This is replaced by the value of the result attribute. When result is empty it is skipped.</dd> 
<dt><b>%u</b></dt> 
<dd>When the result attribute value is an address of the form user@domain, <b>%u</b> is replaced by the local part of the address. When the result has an empty localpart it is skipped.</dd> 
<dt><b>%d</b></dt> 
<dd>When a result attribute value is an address of the form user@domain, <b>%d</b> is replaced by the domain part of the attribute value. When the result is unqualified it is skipped.</dd> 
<dt><b>%[SUD1-9]</b></dt> 
<dd>The upper-case and decimal digit expansions interpolate the parts of the input key rather than the result. Their behavior is identical to that described with <b>query</b>, and in fact because the input key is known in advance, queries whose key does not contain all the information specified in the result template are suppressed and return no results.</dd>
</dl> <dl> 
 
<dd>For example, using &quot;result_format = smtp:[%s]&quot; allows one to use a mailHost attribute as the basis of a <a href="/docs/linux/man/5-transport/">transport</a>(5) table. After applying the result format, multiple values are concatenated as comma separated strings. The expansion_limit and parameter explained below allows one to restrict the number of values in the result, which is especially useful for maps that must return at most one value. <p>The default value <b>%s</b> specifies that each result value should be used as is.</p> <p>This parameter is available with Postfix 2.2 and later.</p> <p>NOTE: DO NOT put quotes around the result format!</p> </dd> 
<dt><b>domain (default: no domain list)</b></dt> 
<dd>This is a list of domain names, paths to files, or &quot;type:table&quot; databases. When specified, only fully qualified search keys with a *non-empty* localpart and a matching domain are eligible for lookup: 'user' lookups, bare domain lookups and &quot;@domain&quot; lookups are not performed. This can significantly reduce the query load on the MySQL server. <pre>    domain = postfix.org, hash:/etc/postfix/searchdomains</pre> <p>It is best not to use SQL to store the domains eligible for SQL lookups.</p> <p>This parameter is available with Postfix 2.2 and later.</p> <p>NOTE: DO NOT define this parameter for <a href="/docs/linux/man/8-local/">local</a>(8) aliases, because the input keys are always unqualified.</p> </dd> 
<dt><b>expansion_limit (default: 0)</b></dt> 
<dd>A limit on the total number of result elements returned (as a comma separated list) by a lookup against the map. A setting of zero disables the limit. Lookups fail with a temporary error if the limit is exceeded. Setting the limit to 1 ensures that lookups do not return multiple values.</dd> 
<dt><b>option_file</b></dt> 
<dd>Read options from the given file instead of the default my.cnf location. This reads options from the <b>[client]</b> option group, optionally followed by options from the group given with <b>option_group</b>. <p>This parameter is available with Postfix 2.11 and later.</p> </dd> 
<dt><b>option_group (default: Postfix &gt;=3.2: client, &lt;= 3.1: empty)</b></dt> 
<dd>Read options from the given group of the mysql options file, after reading options from the <b>[client]</b> group. <p>Postfix 3.2 and later read <b>[client]</b> option group settings by default. To disable this specify no <b>option_file</b> and specify &quot;<b>option_group =</b>&quot; (i.e. an empty value).</p> <p>Postfix 3.1 and earlier don't read <b>[client]</b> option group settings unless a non-empty <b>option_file</b> or <b>option_group</b> value are specified. To enable this, specify, for example, &quot;<b>option_group = client</b>&quot;.</p> <p>This parameter is available with Postfix 2.11 and later.</p> </dd> 
<dt><b>require_result_set (default: yes)</b></dt> 
<dd>If &quot;<b>yes</b>&quot;, require that every query returns a result set. If &quot;<b>no</b>&quot;, treat the absence of a result set as &quot;not found&quot;. <p>This parameter is available with Postfix 3.2 and later.</p> </dd>
</dl> <h2>TLS-RELATED SETTINGS</h2>
<pre></pre>
<p>See https://dev.mysql.com/doc/c-api/en/mysql-options.html or https://mariadb.com/kb/en/mysql_optionsv/ for details of the underlying MYSQL_OPT_SSL_* features.</p>
<dl> 
<dt><b>tls_cert_file</b></dt> 
<dd>File containing client's X509 certificate. <p>This parameter is available with Postfix 2.11 and later.</p> </dd> 
<dt><b>tls_key_file</b></dt> 
<dd>File containing the private key corresponding to <b>tls_cert_file</b>. <p>This parameter is available with Postfix 2.11 and later.</p> </dd> 
<dt><b>tls_CAfile</b></dt> 
<dd>File containing X509 certificates for all of the Certification Authorities the client will recognize. Takes precedence over <b>tls_CApath</b>. <p>This parameter is available with Postfix 2.11 and later.</p> </dd> 
<dt><b>tls_CApath</b></dt> 
<dd>Directory containing X509 Certification Authority certificates in separate individual files. <p>This parameter is available with Postfix 2.11 and later.</p> </dd> 
<dt><b>tls_ciphers</b></dt> 
<dd>The list of permissible ciphers for SSL encryption. <p>This parameter is available with Postfix 2.11 and later.</p> </dd> 
<dt><b>tls_verify_cert (default: no)</b></dt> 
<dd>Verify that the server's name matches the common name in the certificate. <p>This parameter is available with Postfix 2.11 and later.</p> </dd>
</dl> <h2>USING MYSQL STORED PROCEDURES</h2>
<pre></pre>
<p>Postfix 3.2 and later support calling a stored procedure instead of using a SELECT statement in the query, e.g.</p>

<pre>    <b>query</b> = CALL lookup('%s')</pre>
<p>The previously described '%' expansions can be used in the parameter(s) to the stored procedure.</p>
<p>By default, every stored procedure call must return a result set, i.e. every code path must execute a SELECT statement that returns a result set (instead of storing its results in a table). With &quot;<b>require_result_set = no</b>&quot;, the absence of a result set is treated as &quot;not found&quot;.</p>
<p>A stored procedure must not return multiple result sets. That is, there must be no code path that executes multiple SELECT statements that return a result (instead of storing their results in a table).</p>
<p>The following is an example of a stored procedure returning a single result set:</p>

<pre>CREATE [DEFINER=`user`@`host`] PROCEDURE
`lookup`(IN `param` VARCHAR(255))
    READS SQL DATA
    SQL SECURITY INVOKER
    BEGIN
        select goto from alias where address=param;
    END</pre> <h2>OBSOLETE MAIN.CF PARAMETERS</h2>
<pre></pre>
<p>For compatibility with other Postfix lookup tables, MySQL parameters can also be defined in main.cf. In order to do that, specify as MySQL source a name that doesn't begin with a slash or a dot. The MySQL parameters will then be accessible as the name you've given the source in its definition, an underscore, and the name of the parameter. For example, if the map is specified as &quot;mysql:<i>mysqlname</i>&quot;, the parameter &quot;hosts&quot; would be defined in main.cf as &quot;<i>mysqlname</i>_hosts&quot;.</p>
<p>Note: with this form, the passwords for the MySQL sources are written in main.cf, which is normally world-readable. Support for this form will be removed in a future Postfix version.</p> <h2>OBSOLETE QUERY INTERFACE</h2>
<pre></pre>
<p>This section describes an interface that is deprecated as of Postfix 2.2. It is replaced by the more general <b>query</b> interface described above. If the <b>query</b> parameter is defined, the legacy parameters described here ignored. Please migrate to the new interface as the legacy interface may be removed in a future release.</p>
<p>The following parameters can be used to fill in a SELECT template statement of the form:</p>

<pre>    SELECT [<b>select_field</b>]
    FROM [<b>table</b>]
    WHERE [<b>where_field</b>] = '%s'
          [<b>additional_conditions</b>]</pre>
<p>The specifier %s is replaced by the search string, and is escaped so if it contains single quotes or other odd characters, it will not cause a parse error, or worse, a security problem.</p>
<dl> 
<dt><b>select_field</b></dt> 
<dd>The SQL &quot;select&quot; parameter. Example: <pre>    <b>select_field</b> = forw_addr</pre> </dd> 
<dt><b>table</b></dt> 
<dd>The SQL &quot;select .. from&quot; table name. Example: <pre>    <b>table</b> = mxaliases</pre> </dd> 
<dt><b>where_field</b></dt> 
<dd>The SQL &quot;select .. where&quot; parameter. Example: <pre>    <b>where_field</b> = alias</pre> </dd> 
<dt><b>additional_conditions</b></dt> 
<dd>Additional conditions to the SQL query. Example: <pre>    <b>additional_conditions</b> = AND status = 'paid'</pre> </dd>
</dl> <h2>SEE ALSO</h2>
<pre>postmap(1), Postfix lookup table maintenance
postconf(5), configuration parameters
ldap_table(5), LDAP lookup tables
pgsql_table(5), PostgreSQL lookup tables
sqlite_table(5), SQLite lookup tables</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview
MYSQL_README, Postfix MYSQL client guide</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>MySQL support was introduced with Postfix version 1.0.</p> <h2>AUTHOR(S)</h2>
<pre>Original implementation by:
Scott Cotton, Joshua Marcus
IC Group, Inc.
Further enhancements by:
Liviu Daia
Institute of Mathematics of the Romanian Academy
P.O. BOX 1-764
RO-014700 Bucharest, ROMANIA
Stored-procedure support by John Fawcett.
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
