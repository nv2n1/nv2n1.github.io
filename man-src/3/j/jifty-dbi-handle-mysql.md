---
title: "Jifty::DBI::Handle::mysql(3)"
name: "jifty-dbi-handle-mysql"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-handle-mysql/"
description: "Jifty::DBI::Handle::mysql – This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of MySQL."
---

<pre>  Jifty::DBI::Handle::mysql - A mysql specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of Jifty::DBI::Handle that compensates for some of the idiosyncrasies of MySQL.</p> <h2>METHODS</h2> <h3>insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p>
<p>If the insert succeeds, returns the id of the insert, otherwise, returns a Class::ReturnValue object with the error reported.</p> <h3>database_version</h3>
<p>Returns the mysql version, trimming off any -foo identifier</p> <h3>case_sensitive</h3>
<p>Returns undef, since mysql's searches are not case sensitive by default</p> <h3>rename_column ( table =&gt; $table, column =&gt; $old_column, to =&gt; $new_column )</h3>
<p>rename column, die if fails</p> <h2>AUTHOR</h2>
<p>Jesse Vincent, jesse@fsck.com</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI, Jifty::DBI::Handle, DBD::mysql</p>
