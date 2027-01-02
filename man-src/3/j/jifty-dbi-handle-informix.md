---
title: "Jifty::DBI::Handle::Informix(3)"
name: "jifty-dbi-handle-informix"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-handle-informix/"
description: "Jifty::DBI::Handle::Informix – This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of Informix."
---

<pre>  Jifty::DBI::Handle::Informix - An Informix specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of Informix.</p> <h2>METHODS</h2> <h3>insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p>
<p>If the insert succeeds, returns the id of the insert, otherwise, returns a Class::ReturnValue object with the error reported.</p> <h3>case_sensitive</h3>
<p>Returns 1, since Informix's searches are case sensitive by default</p> <h3>apply_limits STATEMENTREF ROWS_PER_PAGE FIRST_ROW</h3>
<p>takes an SQL SELECT statement and massages it to return ROWS_PER_PAGE starting with FIRST_ROW;</p> <h3>disconnect</h3>
<p>Disconnects and removes the reference to the handle for Informix.</p> <h3>distinct_query STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</p> <h2>AUTHOR</h2>
<p>Oliver Tappe, oliver@akso.de</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Jifty::DBI</p>
