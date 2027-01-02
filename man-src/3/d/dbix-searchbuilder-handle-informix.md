---
title: "DBIx::SearchBuilder::Handle::Informix(3)"
name: "dbix-searchbuilder-handle-informix"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-handle-informix/"
description: "DBIx::SearchBuilder::Handle::Informix – This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of Informix."
---

<pre>  DBIx::SearchBuilder::Handle::Informix - An Informix specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of Informix.</p> <h2>METHODS</h2> <h3>Insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p>
<p>If the insert succeeds, returns the id of the insert, otherwise, returns a Class::ReturnValue object with the error reported.</p> <h3>CaseSensitive</h3>
<p>Returns 1, since Informix's searches are case sensitive by default</p> <h3>BuildDSN</h3>
<p>Builder for Informix DSNs.</p> <h3>ApplyLimits STATEMENTREF ROWS_PER_PAGE FIRST_ROW</h3>
<p>takes an SQL SELECT statement and massages it to return ROWS_PER_PAGE starting with FIRST_ROW;</p> <h3>DistinctQuery STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</p>
