---
title: "sqlite_table(5)"
name: "sqlite_table"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sqlite_table/"
description: "sqlite_table – Postfix SQLite configuration"
---

<p>sqlite_table – Postfix SQLite configuration</p> <h2>SYNOPSIS</h2>
<pre><code>postmap -q "string" sqlite:/etc/postfix/filename
postmap -q - sqlite:/etc/postfix/filename &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The Postfix mail system uses optional tables for address rewriting or mail routing. These tables are usually in <b>lmdb:</b>, <b>cdb:</b>, <b>hash:</b>, or <b>dbm:</b> format.</p>
<p>Alternatively, lookup tables can be specified as SQLite databases. To find out what types of lookup tables your Postfix system supports use the &quot;<b>postconf -m</b>&quot; command.</p>
<p>In order to use SQLite lookups, define an SQLite source as a lookup table in main.cf, for example:</p>
<pre>    alias_maps = sqlite:/etc/postfix/sqlite-aliases.cf</pre>
<p>The file /etc/postfix/sqlite-aliases.cf has the same format as the Postfix main.cf file, and can specify the parameters described below.</p> <h2>LIST MEMBERSHIP</h2>
<pre></pre>
<p>When using SQL to store lists such as $mynetworks, $mydestination, $relay_domains, $local_recipient_maps, etc., it is important to understand that the table must store each list member as a separate key. The table lookup verifies the *existence* of the key. See &quot;Postfix lists versus tables&quot; in the DATABASE_README document for a discussion.</p>
<p>Do NOT create tables that return the full list of domains in $mydestination or $relay_domains etc., or IP addresses in $mynetworks.</p>
<p>DO create tables with each matching item as a key and with an arbitrary value. With SQL databases it is not uncommon to return the key itself or a constant value.</p> <h2>SQLITE PARAMETERS</h2>
<pre></pre>
<dl> 
<dt><b>dbpath</b></dt> 
<dd>The SQLite database file location. Example: <pre>    dbpath = customer_database</pre> </dd> 
<dt><b>query</b></dt> 
<dd>The SQL query template used to search the database, where <b>%s</b> is a substitute for the address Postfix is trying to resolve, e.g. <pre>    query = SELECT replacement FROM aliases WHERE mailbox = '%s'</pre> <p>This parameter supports the following '%' expansions:</p> </dd>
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
<dd>This is a list of domain names, paths to files, or &quot;type:table&quot; databases. When specified, only fully qualified search keys with a *non-empty* localpart and a matching domain are eligible for lookup: 'user' lookups, bare domain lookups and &quot;@domain&quot; lookups are not performed. This can significantly reduce the query load on the SQLite server. <pre>    domain = postfix.org, hash:/etc/postfix/searchdomains</pre> <p>It is best not to use SQL to store the domains eligible for SQL lookups.</p> <p>This parameter is available with Postfix 2.2 and later.</p> <p>NOTE: DO NOT define this parameter for <a href="/docs/linux/man/8-local/">local</a>(8) aliases, because the input keys are always unqualified.</p> </dd> 
<dt><b>expansion_limit (default: 0)</b></dt> 
<dd>A limit on the total number of result elements returned (as a comma separated list) by a lookup against the map. A setting of zero disables the limit. Lookups fail with a temporary error if the limit is exceeded. Setting the limit to 1 ensures that lookups do not return multiple values.</dd>
</dl> <h2>OBSOLETE MAIN.CF PARAMETERS</h2>
<pre></pre>
<p>For compatibility with other Postfix lookup tables, SQLite parameters can also be defined in main.cf. In order to do that, specify as SQLite source a name that doesn't begin with a slash or a dot. The SQLite parameters will then be accessible as the name you've given the source in its definition, an underscore, and the name of the parameter. For example, if the map is specified as &quot;sqlite:<i>sqlitename</i>&quot;, the parameter &quot;query&quot; would be defined in main.cf as &quot;<i>sqlitename</i>_query&quot;.</p> <h2>OBSOLETE QUERY INTERFACE</h2>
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
mysql_table(5), MySQL lookup tables
pgsql_table(5), PostgreSQL lookup tables</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview
SQLITE_README, Postfix SQLITE howto</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>SQLite support was introduced with Postfix version 2.8.</p> <h2>AUTHOR(S)</h2>
<pre>Original implementation by:
Axel Steiner</pre>
