---
title: "Cassandra::Client::ResultSet(3)"
name: "cassandra-client-resultset"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cassandra-client-resultset/"
description: "Cassandra::Client::ResultSet"
---

<p>Cassandra::Client::ResultSet</p> <h2>VERSION</h2>
<p>version 0.21</p> <h2>METHODS</h2>
<dl> 
<dt>$result-&gt;<b>rows()</b></dt> 
<dd>Returns an arrayref of all rows in the ResultSet. Each row will be represented as an arrayref with cells. To find column names, see &quot;column_names&quot;.</dd> 
<dt>$result-&gt;<b>row_hashes()</b></dt> 
<dd>Returns an arrayref of all rows in the ResultSet. Each row will be represented as a hashref with cells.</dd> 
<dt>$result-&gt;<b>column_names()</b></dt> 
<dd>Returns an arrayref with the names of the columns in the result set, to be used with rows returned from rows().</dd> 
<dt>$result-&gt;<b>next_page()</b></dt> 
<dd>Returns a string pointing to the next Cassandra result page, if any. Used internally by &quot;$client-&gt;each_page()&quot;, but can be used to implement custom pagination logic.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tom van der Woerdt &lt;tvdw@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Tom van der Woerdt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
