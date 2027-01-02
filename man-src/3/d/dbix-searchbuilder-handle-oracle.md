---
title: "DBIx::SearchBuilder::Handle::Oracle(3)"
name: "dbix-searchbuilder-handle-oracle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-handle-oracle/"
description: "DBIx::SearchBuilder::Handle::Oracle – This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of Oracle."
---

<pre>  DBIx::SearchBuilder::Handle::Oracle - An oracle specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of Oracle.</p> <h2>METHODS</h2> <h3>Connect PARAMHASH: Driver, Database, Host, User, Password</h3>
<p>Takes a paramhash and connects to your DBI datasource.</p> <h3>BuildDSN</h3>
<p>Customized version of &quot;BuildDSN&quot; in DBIx::SearchBuilder::Handle method.</p>
<p>Takes additional argument SID. Database argument used unless SID provided. Two forms of DSN are generated depending on whether Host defined or not:</p>

<pre>    dbi:Oracle:sid=&lt;SID&gt;;host=...[;port=...]
    dbi:Oracle:&lt;SID&gt;
</pre>
<p>Read details in documentation for DBD::Oracle module.</p> <h3>Insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p> <h3>InsertFromSelect</h3>
<p>Customization of &quot;InsertFromSelect&quot; in DBIx::SearchBuilder::Handle.</p>
<p>Unlike other DBs Oracle needs:</p>
<ul> <li>id generated from sequences for every new record.</li> <li>query wrapping in parens.</li>
</ul>
<p><b>NOTE</b> that on Oracle there is a limitation on the query. Every column in the result should have unique name or alias, for example the following query would generate &quot;ORA-00918: column ambiguously defined&quot; error:</p>

<pre>    SELECT g.id, u.id FROM ...
</pre>
<p>Solve with aliases:</p>

<pre>    SELECT g.id AS group_id, u.id AS user_id FROM ...
</pre> <h3>KnowsBLOBs</h3>
<p>Returns 1 if the current database supports inserts of BLOBs automatically. Returns undef if the current database must be informed of BLOBs for inserts.</p> <h3>BLOBParams FIELD_NAME FIELD_TYPE</h3>
<p>Returns a hash ref for the bind_param call to identify BLOB types used by the current database for a particular column type. The current Oracle implementation only supports ORA_CLOB types (112).</p> <h3>ApplyLimits STATEMENTREF ROWS_PER_PAGE FIRST_ROW</h3>
<p>takes an SQL SELECT statement and massages it to return ROWS_PER_PAGE starting with FIRST_ROW;</p> <h3>DistinctQuery STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</p> <h3>BinarySafeBLOBs</h3>
<p>Return undef, as Oracle doesn't support binary-safe CLOBS</p> <h3>DatabaseVersion</h3>
<p>Returns value of ORA_OCI constant, see &quot;Constants&quot; in DBI.</p> <h3>SimpleDateTimeFunctions</h3>
<p>Returns hash reference with specific date time functions of this database for &quot;DateTimeFunction&quot; in DBIx::SearchBuilder::Handle.</p> <h3>ConvertTimezoneFunction</h3>
<p>Custom implementation of &quot;ConvertTimezoneFunction&quot; in DBIx::SearchBuilder::Handle.</p>
<p>Use the following query to get list of timezones:</p>

<pre>    SELECT tzname FROM v$timezone_names;
</pre>
<p>Read Oracle's docs about timezone files:</p>

<pre>    http://download.oracle.com/docs/cd/B14117_01/server.101/b10749/ch4datetime.htm#i1006667
</pre>
