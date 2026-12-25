---
title: "pgsql_table(5)"
name: "pgsql_table"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pgsql_table/"
description: "pgsql_table – Postfix PostgreSQL client configuration"
---

<p>pgsql_table – Postfix PostgreSQL client configuration</p> <h2>SYNOPSIS</h2>
<pre><code>postmap -q "string" pgsql:/etc/postfix/filename
postmap -q - pgsql:/etc/postfix/filename &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The Postfix mail system uses optional tables for address rewriting or mail routing. These tables are usually in <b>lmdb:</b>, <b>cdb:</b>, <b>hash:</b>, or <b>dbm:</b> format.</p>
<p>Alternatively, lookup tables can be specified as PostgreSQL databases. To find out what types of lookup tables your Postfix system supports use the &quot;<b>postconf -m</b>&quot; command.</p>
<p>In order to use PostgreSQL lookups, define a PostgreSQL source as a lookup table in main.cf, for example:</p>
<pre>    alias_maps = pgsql:/etc/postfix/pgsql-aliases.cf</pre>
<p>The file /etc/postfix/pgsql-aliases.cf has the same format as the Postfix main.cf file, and can specify the parameters described below.</p> <h2>LIST MEMBERSHIP</h2>
<pre></pre>
<p>When using SQL to store lists such as $mynetworks, $mydestination, $relay_domains, $local_recipient_maps, etc., it is important to understand that the table must store each list member as a separate key. The table lookup verifies the *existence* of the key. See &quot;Postfix lists versus tables&quot; in the DATABASE_README document for a discussion.</p>
<p>Do NOT create tables that return the full list of domains in $mydestination or $relay_domains etc., or IP addresses in $mynetworks.</p>
<p>DO create tables with each matching item as a key and with an arbitrary value. With SQL databases it is not uncommon to return the key itself or a constant value.</p> <h2>PGSQL PARAMETERS</h2>
<pre></pre>
<dl> 
<dt><b>hosts</b></dt> 
<dd>The hosts that Postfix will try to connect to and query from. Besides a PostgreSQL connection URI, this setting supports the historical forms <b>unix:/</b><i>pathname</i> for UNIX-domain sockets and <b>inet:</b><i>host:port</i> for TCP connections, where the <b>unix:</b> and <b>inet:</b> prefixes are accepted and ignored for backwards compatibility. Examples: <pre>    hosts = postgresql://username@example.com/<i>databasename</i>?sslmode=require
    hosts = postgres://user:secret@localhost
    hosts = inet:host1.some.domain inet:host2.some.domain:port
    hosts = host1.some.domain host2.some.domain:port
    hosts = unix:/file/name</pre> <p>See https://www.postgresql.org/docs/current/libpq-connect.html for the supported connection URI syntax.</p> <p>The hosts are tried in random order. The connections are automatically closed after being idle for about 1 minute, and are re-opened as necessary. See <b>idle_interval</b> for details.</p> <p>NOTE: if the <b>hosts</b> setting specifies a PostgreSQL connection URI, the Postfix PostgreSQL client will ignore the <b>dbname</b>, <b>user</b>, and <b>password</b> settings for that connection.</p> <p>NOTE: if the <b>hosts</b> setting specifies only one server, this client assumes that the target is a load balancer and will reconnect immediately after a single failure. With Postfix versions 3.9 and earlier, specify the same server twice.</p> </dd> 
<dt><b>user</b></dt> 
 
<dt><b>password</b></dt> 
<dd>The user name and password to log into the pgsql server. Example: <pre>    user = someone
    password = some_password</pre> <p>The <b>user</b> and <b>password</b> settings are ignored for <b>hosts</b> connections that are specified as an URI.</p> </dd> 
<dt><b>dbname</b></dt> 
<dd>The database name on the servers. Example: <pre>    dbname = customer_database</pre> <p>The <b>dbname</b> setting is ignored for <b>hosts</b> connections that are specified as an URI.</p> <p>The <b>dbname</b> setting is required with Postfix 3.10 and later, when <b>hosts</b> specifies any non-URI connection; it is always required with earlier Postfix versions.</p> </dd> 
<dt><b>encoding</b></dt> 
<dd>The encoding used by the database client. The default setting is: <pre>    encoding = UTF8</pre> <p>Historically, the database client was hard coded to use LATIN1 in an attempt to disable multibyte character support.</p> <p>This feature is available in Postfix 3.8 and later.</p> </dd> 
<dt><b>idle_interval (default: 60)</b></dt> 
<dd>The number of seconds after which an idle database connection will be closed. <p>This feature is available in Postfix 3.9 and later.</p> </dd> 
<dt><b>retry_interval (default: 60)</b></dt> 
<dd>The number of seconds that a database connection will be skipped after an error. <p>NOTE: if the <b>hosts</b> setting specifies only one server, this client assumes that the target is a load balancer and will reconnect immediately after a single failure. With Postfix versions 3.9 and earlier, specify the same server twice.</p> <p>This feature is available in Postfix 3.9 and later.</p> </dd> 
<dt><b>query</b></dt> 
<dd>The SQL query template used to search the database, where <b>%s</b> is a substitute for the address Postfix is trying to resolve, e.g. <pre>    query = SELECT replacement FROM aliases WHERE mailbox = '%s'</pre> <p>This parameter supports the following '%' expansions:</p> </dd>
</dl> <dl> 
<dt><b>%%</b></dt> 
<dd>This is replaced by a literal '%' character. (Postfix 2.2 and later)</dd> 
<dt><b>%s</b></dt> 
<dd>This is replaced by the input key. SQL quoting is used to make sure that the input key does not add unexpected metacharacters.</dd> 
<dt><b>%u</b></dt> 
<dd>When the input key is an address of the form user@domain, <b>%u</b> is replaced by the SQL quoted local part of the address. Otherwise, <b>%u</b> is replaced by the entire search string. If the localpart is empty, the query is suppressed and returns no results.</dd> 
<dt><b>%d</b></dt> 
<dd>When the input key is an address of the form user@domain, <b>%d</b> is replaced by the SQL quoted domain part of the address. Otherwise, the query is suppressed and returns no results.</dd> 
<dt><b>%[SUD]</b></dt> 
<dd>The upper-case equivalents of the above expansions behave in the <b>query</b> parameter identically to their lower-case counter-parts. With the <b>result_format</b> parameter (see below), they expand the input key rather than the result value.</dd> 
 
<dd>The above %S, %U and %D expansions are available with Postfix 2.2 and later</dd> 
<dt><b>%[1-9]</b></dt> 
<dd>The patterns %1, %2, ... %9 are replaced by the corresponding most significant component of the input key's domain. If the input key is <i>user@mail.example.com</i>, then %1 is <b>com</b>, %2 is <b>example</b> and %3 is <b>mail</b>. If the input key is unqualified or does not have enough domain components to satisfy all the specified patterns, the query is suppressed and returns no results.</dd> 
 
<dd>The above %1, ... %9 expansions are available with Postfix 2.2 and later</dd>
</dl> <dl> 
 
<dd>The <b>domain</b> parameter described below limits the input keys to addresses in matching domains. When the <b>domain</b> parameter is non-empty, SQL queries for unqualified addresses or addresses in non-matching domains are suppressed and return no results. <p>The precedence of this parameter has changed with Postfix 2.2, in prior releases the precedence was, from highest to lowest, <b>select_function</b>, <b>query</b>, <b>select_field</b>, ...</p> <p>With Postfix 2.2 the <b>query</b> parameter has highest precedence, see OBSOLETE QUERY INTERFACES below.</p> <p>NOTE: DO NOT put quotes around the <b>query</b> parameter.</p> </dd> 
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
<dd>This is a list of domain names, paths to files, or &quot;type:table&quot; databases. When specified, only fully qualified search keys with a *non-empty* localpart and a matching domain are eligible for lookup: 'user' lookups, bare domain lookups and &quot;@domain&quot; lookups are not performed. This can significantly reduce the query load on the PostgreSQL server. <pre>    domain = postfix.org, hash:/etc/postfix/searchdomains</pre> <p>It is best not to use SQL to store the domains eligible for SQL lookups.</p> <p>This parameter is available with Postfix 2.2 and later.</p> <p>NOTE: DO NOT define this parameter for <a href="/docs/linux/man/8-local/">local</a>(8) aliases, because the input keys are always unqualified.</p> </dd> 
<dt><b>expansion_limit (default: 0)</b></dt> 
<dd>A limit on the total number of result elements returned (as a comma separated list) by a lookup against the map. A setting of zero disables the limit. Lookups fail with a temporary error if the limit is exceeded. Setting the limit to 1 ensures that lookups do not return multiple values.</dd>
</dl> <h2>OBSOLETE MAIN.CF PARAMETERS</h2>
<pre></pre>
<p>For compatibility with other Postfix lookup tables, PostgreSQL parameters can also be defined in main.cf. In order to do that, specify as PostgreSQL source a name that doesn't begin with a slash or a dot. The PostgreSQL parameters will then be accessible as the name you've given the source in its definition, an underscore, and the name of the parameter. For example, if the map is specified as &quot;pgsql:<i>pgsqlname</i>&quot;, the parameter &quot;hosts&quot; would be defined in main.cf as &quot;<i>pgsqlname</i>_hosts&quot;.</p>
<p>Note: with this form, the passwords for the PostgreSQL sources are written in main.cf, which is normally world-readable. Support for this form will be removed in a future Postfix version.</p> <h2>OBSOLETE QUERY INTERFACES</h2>
<pre></pre>
<p>This section describes query interfaces that are deprecated as of Postfix 2.2. Please migrate to the new <b>query</b> interface as the old interfaces are slated to be phased out.</p>
<dl> 
<dt><b>select_function</b></dt> 
<dd>This parameter specifies a database function name. Example: <pre>    select_function = my_lookup_user_alias</pre> <p>This is equivalent to:</p> <pre>    query = SELECT my_lookup_user_alias('%s')</pre> <p>This parameter overrides the legacy table-related fields (described below). With Postfix versions prior to 2.2, it also overrides the <b>query</b> parameter. Starting with Postfix 2.2, the <b>query</b> parameter has highest precedence, and the <b>select_function</b> parameter is deprecated.</p> </dd>
</dl>
<p>The following parameters (with lower precedence than the <b>select_function</b> interface described above) can be used to build the SQL select statement as follows:</p>

<pre>    SELECT [<b>select_field</b>]
    FROM [<b>table</b>]
    WHERE [<b>where_field</b>] = '%s'
          [<b>additional_conditions</b>]</pre>
<p>The specifier %s is replaced with each lookup by the lookup key and is escaped so if it contains single quotes or other odd characters, it will not cause a parse error, or worse, a security problem.</p>
<p>Starting with Postfix 2.2, this interface is obsoleted by the more general <b>query</b> interface described above. If higher precedence the <b>query</b> or <b>select_function</b> parameters described above are defined, the parameters described here are ignored.</p>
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
<pre>postmap(1), Postfix lookup table manager
postconf(5), configuration parameters
ldap_table(5), LDAP lookup tables
mysql_table(5), MySQL lookup tables
sqlite_table(5), SQLite lookup tables</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview
PGSQL_README, Postfix PostgreSQL client guide</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>PgSQL support was introduced with Postfix version 2.1.</p> <h2>AUTHOR(S)</h2>
<pre>Based on the MySQL client by:
Scott Cotton, Joshua Marcus
IC Group, Inc.
Ported to PostgreSQL by:
Aaron Sethman
Further enhanced by:
Liviu Daia
Institute of Mathematics of the Romanian Academy
P.O. BOX 1-764
RO-014700 Bucharest, ROMANIA</pre>
