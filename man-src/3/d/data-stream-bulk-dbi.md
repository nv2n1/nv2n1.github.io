---
title: "Data::Stream::Bulk::DBI(3)"
name: "data-stream-bulk-dbi"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-dbi/"
description: "Data::Stream::Bulk::DBI – N-at-a-time iteration of DBI statement results."
---

<p>Data::Stream::Bulk::DBI – N-at-a-time iteration of DBI statement results.</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::Stream::Bulk::DBI;
        my $sth = $dbh-&gt;prepare("SELECT hate FROM sql"); # very big resultset
        $sth-&gt;execute;
        return Data::Stream::Bulk::DBI-&gt;new(
                sth =&gt; $sth,
                max_rows =&gt; $n, # how many at a time
                slice =&gt; [ ... ], # if you want to pass the first param to fetchall_arrayref
        );</code></pre><h2>DESCRIPTION</h2>
<p>This implementation of Data::Stream::Bulk api works with DBI statement handles, using &quot;fetchall_arrayref&quot; in DBI.</p>
<p>It fetches &quot;max_rows&quot; at a time (defaults to 500).</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>sth</dt> 
<dd>The statement handle to call &quot;fetchall_arrayref&quot; on.</dd> 
<dt>slice</dt> 
<dd>Passed verbatim as the first param to &quot;fetchall_arrayref&quot;. Should usually be &quot;undef&quot;, provided for completetness.</dd> 
<dt>max_rows</dt> 
<dd>The second param to &quot;fetchall_arrayref&quot;. Controls the size of each buffer. <p>Defaults to 500.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>get_more</dt> 
<dd>See Data::Stream::Bulk::DoneFlag. <p>Calls &quot;fetchall_arrayref&quot; to get the next chunk of rows.</p> </dd> 
<dt>all</dt> 
<dd>Calls &quot;fetchall_arrayref&quot; to get the raminder of the data (without specifying &quot;max_rows&quot;).</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
