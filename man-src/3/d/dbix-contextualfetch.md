---
title: "DBIx::ContextualFetch(3)"
name: "dbix-contextualfetch"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-contextualfetch/"
description: "DBIx::ContextualFetch – Add contextual fetches to DBI"
---

<p>DBIx::ContextualFetch – Add contextual fetches to DBI</p> <h2>SYNOPSIS</h2>
<pre><code>        my $dbh = DBI-&gt;connect(...., { RootClass =&gt; "DBIx::ContextualFetch" });
        # Modified statement handle methods.
        my $rv = $sth-&gt;execute;
        my $rv = $sth-&gt;execute(@bind_values);
        my $rv = $sth-&gt;execute(\@bind_values, \@bind_cols);
        # In addition to the normal DBI sth methods...
        my $row_ref = $sth-&gt;fetch;
        my @row     = $sth-&gt;fetch;
        my $row_ref = $sth-&gt;fetch_hash;
        my %row     = $sth-&gt;fetch_hash;
        my $rows_ref = $sth-&gt;fetchall;
        my @rows     = $sth-&gt;fetchall;
        my $rows_ref = $sth-&gt;fetchall_hash;
        my @tbl      = $sth-&gt;fetchall_hash;</code></pre><h2>DESCRIPTION</h2>
<p>It always struck me odd that DBI didn't take much advantage of Perl's context sensitivity. DBIx::ContextualFetch redefines some of the various fetch methods to fix this oversight. It also adds a few new methods for convenience (though not necessarily efficiency).</p> <h2>SET-UP</h2>
<pre>        my $dbh = DBIx::ContextualFetch-&gt;connect(@info);
        my $dbh = DBI-&gt;connect(@info, { RootClass =&gt; &quot;DBIx::ContextualFetch&quot; });
</pre>
<p>To use this method, you can either make sure that everywhere you normall call DBI-&gt;<b>connect()</b> you either call it on DBIx::ContextualFetch, or that you pass this as your RootClass. After this DBI will Do The Right Thing and pass all its calls through us.</p> <h2>EXTENSIONS</h2> <h3>execute</h3>
<pre>        $rv = $sth-&gt;execute;
        $rv = $sth-&gt;execute(@bind_values);
        $rv = $sth-&gt;execute(\@bind_values, \@bind_cols);
</pre>
<p><b>execute()</b> is enhanced slightly:</p>
<p>If called with no arguments, or with a simple list, <b>execute()</b> operates normally. When when called with two array references, it performs the functions of bind_param, execute and bind_columns similar to the following:</p>

<pre>        $sth-&gt;execute(@bind_values);
        $sth-&gt;bind_columns(undef, @bind_cols);
</pre>
<p>In addition, execute will accept tainted @bind_values. I can't think of what a malicious user could do with a tainted bind value (in the general case. Your application may vary.)</p>
<p>Thus a typical idiom would be:</p>

<pre>        $sth-&gt;execute([$this, $that], [\($foo, $bar)]);
</pre>
<p>Of course, this method provides no way of passing bind attributes through to bind_param or bind_columns. If that is necessary, then you must perform the bind_param, execute, bind_col sequence yourself.</p> <h3>fetch</h3>
<pre>        $row_ref = $sth-&gt;fetch;
        @row     = $sth-&gt;fetch;
</pre>
<p>A context sensitive version of <b>fetch()</b>. When in scalar context, it will act as fetchrow_arrayref. In list context it will use fetchrow_array.</p> <h3>fetch_hash</h3>
<pre>        $row_ref = $sth-&gt;fetch_hash;
        %row     = $sth-&gt;fetch_hash;
</pre>
<p>A modification on fetchrow_hashref. When in scalar context, it acts just as <b>fetchrow_hashref()</b> does. In list context it returns the complete hash.</p> <h3>fetchall</h3>
<pre>        $rows_ref = $sth-&gt;fetchall;
        @rows     = $sth-&gt;fetchall;
</pre>
<p>A modification on fetchall_arrayref. In scalar context it acts as fetchall_arrayref. In list it returns an array of references to rows fetched.</p> <h3>fetchall_hash</h3>
<pre>        $rows_ref = $sth-&gt;fetchall_hash;
        @rows     = $sth-&gt;fetchall_hash;
</pre>
<p>A mating of <b>fetchall_arrayref()</b> with <b>fetchrow_hashref()</b>. It gets all rows from the hash, each as hash references. In scalar context it returns a reference to an array of hash references. In list context it returns a list of hash references.</p> <h2>ORIGINAL AUTHOR</h2>
<p>Michael G Schwern as part of Ima::DBI</p> <h2>CURRENT MAINTAINER</h2>
<p>Tony Bowden &lt;tony@tmtm.com&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DBI. Ima::DBI. Class::DBI.</p>
