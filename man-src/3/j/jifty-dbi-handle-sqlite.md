---
title: "Jifty::DBI::Handle::SQLite(3)"
name: "jifty-dbi-handle-sqlite"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-handle-sqlite/"
description: "Jifty::DBI::Handle::SQLite – This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of SQLite."
---

<pre>  Jifty::DBI::Handle::SQLite -- A SQLite specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of SQLite.</p> <h2>METHODS</h2> <h3>database_version</h3>
<p>Returns the version of the SQLite library which is used, e.g., &quot;2.8.0&quot;. SQLite can only return short variant.</p> <h3>insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p>
<p>If the insert succeeds, returns the id of the insert, otherwise, returns a Class::ReturnValue object with the error reported.</p> <h3>case_sensitive</h3>
<p>Returns 1, since SQLite's searches are case sensitive by default. Note, however, SQLite's &quot;like&quot; operator is case <i>in</i>sensitive.</p> <h3>distinct_count STATEMENTREF</h3>
<p>takes an incomplete SQL SELECT statement and massages it to return a DISTINCT result count</p> <h3>rename_column ( table =&gt; $table, column =&gt; $old_column, to =&gt; $new_column )</h3>
<p>rename column</p> <h2>AUTHOR</h2>
<p>Jesse Vincent, jesse@fsck.com</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Jifty::DBI</p>
