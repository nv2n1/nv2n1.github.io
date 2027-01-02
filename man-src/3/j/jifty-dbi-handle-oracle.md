---
title: "Jifty::DBI::Handle::Oracle(3)"
name: "jifty-dbi-handle-oracle"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-handle-oracle/"
description: "Jifty::DBI::Handle::Oracle – This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of Oracle."
---

<pre>  Jifty::DBI::Handle::Oracle - An oracle specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of Oracle.</p> <h2>METHODS</h2> <h3>connect PARAMHASH: Driver, Database, Host, User, Password</h3>
<p>Takes a paramhash and connects to your DBI datasource.</p> <h3>database_version</h3>
<p>Returns value of ORA_OCI constant, see &quot;Constants&quot; in DBD::Oracle.</p> <h3>insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p> <h3>build_dsn PARAMHASH</h3>
<p>Takes a bunch of parameters:</p>
<p>Required: Driver, Database or Host/SID, Optional: Port and RequireSSL</p>
<p>Builds a dsn suitable for an Oracle DBI connection</p> <h3>blob_params column_NAME column_type</h3>
<p>Returns a hash ref for the bind_param call to identify BLOB types used by the current database for a particular column type. The current Oracle implementation only supports ORA_CLOB types (112).</p> <h3>apply_limits STATEMENTREF ROWS_PER_PAGE FIRST_ROW</h3>
<p>takes an SQL SELECT statement and massages it to return ROWS_PER_PAGE starting with FIRST_ROW;</p> <h3>distinct_query STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</p> <h2>AUTHOR</h2>
<p>Jesse Vincent, jesse@fsck.com</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI, Jifty::DBI::Handle, DBD::Oracle</p>
