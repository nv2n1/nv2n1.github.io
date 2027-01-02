---
title: "Jifty::DBI::Handle::Pg(3)"
name: "jifty-dbi-handle-pg"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-handle-pg/"
description: "Jifty::DBI::Handle::Pg – This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of Postgres."
---

<pre>  Jifty::DBI::Handle::Pg - A Postgres specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of Postgres.</p> <h2>METHODS</h2> <h3>connect</h3>
<p>connect takes a hashref and passes it off to SUPER::connect; Forces the timezone to GMT, returns a database handle.</p> <h3>insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p>
<p>In case of insert failure, returns a Class::ReturnValue object preloaded with error info</p> <h3>id_sequence_name TABLE</h3>
<p>Takes a TABLE name and returns the name of the sequence of the primary key for that table.</p> <h3>blob_params column_NAME column_type</h3>
<p>Returns a hash ref for the bind_param call to identify BLOB types used by the current database for a particular column type. The current Postgres implementation only supports BYTEA types.</p> <h3>apply_limits STATEMENTREF ROWS_PER_PAGE FIRST_ROW</h3>
<p>takes an SQL SELECT statement and massages it to return ROWS_PER_PAGE starting with FIRST_ROW;</p> <h3>_make_clause_case_insensitive column operator VALUE</h3>
<p>Takes a column, operator and value. performs the magic necessary to make your database treat this clause as case insensitive.</p>
<p>Returns a column operator value triple.</p> <h3>distinct_query STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</p> <h3>canonical_true</h3>
<p>The canonical true value in Postgres is 't'.</p> <h3>canonical_false</h3>
<p>The canonical false value in Postgres is 'f'.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI, Jifty::DBI::Handle, DBD::Pg</p>
