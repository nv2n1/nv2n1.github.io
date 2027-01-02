---
title: "DBIx::SearchBuilder::Handle::Pg(3)"
name: "dbix-searchbuilder-handle-pg"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-handle-pg/"
description: "DBIx::SearchBuilder::Handle::Pg – This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of Postgres."
---

<pre>  DBIx::SearchBuilder::Handle::Pg - A Postgres specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of Postgres.</p> <h2>METHODS</h2> <h3>Connect</h3>
<p>Connect takes a hashref and passes it off to SUPER::Connect; Forces the timezone to GMT it returns a database handle.</p> <h3>BuildDSN</h3>
<p>Extend &quot;BuildDNS&quot; in DBIx::SearchBuilder::Handle to force &quot;client_encoding&quot; to be UTF-8, so that character strings can be safely passed to, and retrieved from, the database. See &quot;Encoding&quot; in DBD::Pg.</p> <h3>Insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p>
<p>In case of insert failure, returns a Class::ReturnValue object preloaded with error info.</p> <h3>InsertQueryString</h3>
<p>Postgres sepcific overriding method for &quot;InsertQueryString&quot; in DBIx::SearchBuilder::Handle.</p> <h3>IdSequenceName TABLE</h3>
<p>Takes a TABLE name and returns the name of the sequence of the primary key for that table.</p> <h3>BinarySafeBLOBs</h3>
<p>Return undef, as no current version of postgres supports binary-safe blobs</p> <h3>ApplyLimits STATEMENTREF ROWS_PER_PAGE FIRST_ROW</h3>
<p>takes an SQL SELECT statement and massages it to return ROWS_PER_PAGE starting with FIRST_ROW;</p> <h3>_MakeClauseCaseInsensitive FIELD OPERATOR VALUE</h3>
<p>Takes a field, operator and value. performs the magic necessary to make your database treat this clause as case insensitive.</p>
<p>Returns a FIELD OPERATOR VALUE triple.</p> <h3>DistinctQuery STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</p> <h3>SimpleDateTimeFunctions</h3>
<p>Returns hash reference with specific date time functions of this database for &quot;DateTimeFunction&quot; in DBIx::SearchBuilder::Handle.</p> <h3>ConvertTimezoneFunction</h3>
<p>Custom implementation of &quot;ConvertTimezoneFunction&quot; in DBIx::SearchBuilder::Handle.</p>
<p>In Pg time and timestamp data types may be &quot;with time zone&quot; or &quot;without time zone&quot;. So if Field argument is timestamp &quot;with time zone&quot; then From argument is not required and is useless. Otherwise From argument identifies time zone of the Field argument that is &quot;without time zone&quot;.</p>
<p>For consistency with other DBs use timestamp columns without time zones and provide From argument.</p>
