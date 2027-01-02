---
title: "Jifty::DBI::Handle::Sybase(3)"
name: "jifty-dbi-handle-sybase"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-handle-sybase/"
description: "Jifty::DBI::Handle::Sybase – This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of Sybase."
---

<pre>  Jifty::DBI::Handle::Sybase -- a Sybase specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of Sybase.</p> <h2>METHODS</h2> <h3>insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p>
<p>If the insert succeeds, returns the id of the insert, otherwise, returns a Class::ReturnValue object with the error reported.</p> <h3>database_version</h3>
<p>return the database version, trimming off any -foo identifier</p> <h3>case_sensitive</h3>
<p>Returns undef, since Sybase's searches are not case sensitive by default</p> <h3>distinct_query STATEMENTREF</h3>
<p>Takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</p> <h2>AUTHOR</h2>
<p>Jesse Vincent, jesse@fsck.com</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI, Jifty::DBI::Handle, DBD::Sybase</p>
