---
title: "DBIx::SearchBuilder::Handle::MariaDB(3)"
name: "dbix-searchbuilder-handle-mariadb"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-handle-mariadb/"
description: "DBIx::SearchBuilder::Handle::MariaDB – This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of MySQL."
---

<pre>  DBIx::SearchBuilder::Handle::MariaDB - A MariaDB specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of MySQL.</p> <h2>METHODS</h2> <h3>Insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p>
<p>If the insert succeeds, returns the id of the insert, otherwise, returns a Class::ReturnValue object with the error reported.</p> <h3>KnowsBLOBs</h3>
<p>Returns 1 if the current database supports inserts of BLOBs automatically. Returns undef if the current database must be informed of BLOBs for inserts.</p> <h3>BLOBParams FIELD_NAME FIELD_TYPE</h3>
<p>Returns a hash ref for the bind_param call to identify BLOB types used by the current database for a particular column type.</p> <h3>SimpleUpdateFromSelect</h3>
<p>Customization of &quot;SimpleUpdateFromSelect&quot; in DBIx::SearchBuilder::Handle. Mysql doesn't support update with subqueries when those fetch data from the table that is updated.</p> <h3>DatabaseVersion</h3>
<p>Returns the MariaDB version, trimming off any -foo identifier</p> <h3>CaseSensitive</h3>
<p>Returns undef, since MariaDB's searches are not case sensitive by default</p> <h3>SimpleDateTimeFunctions</h3>
<p>Returns hash reference with specific date time functions of this database for &quot;DateTimeFunction&quot; in DBIx::SearchBuilder::Handle.</p> <h3>ConvertTimezoneFunction</h3>
<p>Custom implementation of &quot;ConvertTimezoneFunction&quot; in DBIx::SearchBuilder::Handle.</p>
<p>Use the following query to get list of timezones:</p>

<pre>    SELECT Name FROM mysql.time_zone_name;
</pre>
<p>See also details on how MariaDB works with mysql timezone tables</p>

<pre>    https://mariadb.com/kb/en/time-zones/
</pre> <h3>QuoteName</h3>
<p>Quote table or column name to avoid reserved word errors.</p> <h3>HasSupportForCombineSearchAndCount</h3>
<p>MariaDB 10.2+ supports this.</p>
