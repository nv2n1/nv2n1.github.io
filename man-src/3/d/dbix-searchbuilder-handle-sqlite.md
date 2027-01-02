---
title: "DBIx::SearchBuilder::Handle::SQLite(3)"
name: "dbix-searchbuilder-handle-sqlite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-handle-sqlite/"
description: "DBIx::SearchBuilder::Handle::SQLite – This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of SQLite."
---

<pre>  DBIx::SearchBuilder::Handle::SQLite -- A SQLite specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of SQLite.</p> <h2>METHODS</h2> <h3>DatabaseVersion</h3>
<p>Returns the version of the SQLite library which is used, e.g., &quot;2.8.0&quot;. SQLite can only return short variant.</p> <h3>Insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p>
<p>If the insert succeeds, returns the id of the insert, otherwise, returns a Class::ReturnValue object with the error reported.</p> <h3>CaseSensitive</h3>
<p>Returns undef, since SQLite's searches are not case sensitive by default</p> <h3>DistinctCount STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result count</p> <h3>SimpleDateTimeFunctions</h3>
<p>Returns hash reference with specific date time functions of this database for &quot;DateTimeFunction&quot; in DBIx::SearchBuilder::Handle.</p>
