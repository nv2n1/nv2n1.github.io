---
title: "CPANDB(3)"
name: "cpandb"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpandb/"
description: "CPANDB – A unified database of CPAN metadata information"
---

<p>CPANDB – A unified database of CPAN metadata information</p> <h2>DESCRIPTION</h2>
<p><b>CPANDB</b> is an module for accessing CPAN metadata merged from many different CPAN websites into a single object model, downloaded automatically and without the need for any configuration.</p> <h2>METHODS</h2> <h3>dsn</h3>
<pre>  my $string = CPANDB-&gt;dsn;
</pre>
<p>The &quot;dsn&quot; accessor returns the DBI connection string used to connect to the SQLite database as a string.</p> <h3>dbh</h3>
<pre>  my $handle = CPANDB-&gt;dbh;
</pre>
<p>To reliably prevent potential SQLite deadlocks resulting from multiple connections in a single process, each ORLite package will only ever maintain a single connection to the database.</p>
<p>During a transaction, this will be the same (cached) database handle.</p>
<p>Although in most situations you should not need a direct DBI connection handle, the &quot;dbh&quot; method provides a method for getting a direct connection in a way that is compatible with connection management in ORLite.</p>
<p>Please note that these connections should be short-lived, you should never hold onto a connection beyond your immediate scope.</p>
<p>The transaction system in ORLite is specifically designed so that code using the database should never have to know whether or not it is in a transation.</p>
<p>Because of this, you should <b>never</b> call the -&gt;disconnect method on the database handles yourself, as the handle may be that of a currently running transaction.</p>
<p>Further, you should do your own transaction management on a handle provided by the &lt;dbh&gt; method.</p>
<p>In cases where there are extreme needs, and you <b>absolutely</b> have to violate these connection handling rules, you should create your own completely manual DBI-&gt;connect call to the database, using the connect string provided by the &quot;dsn&quot; method.</p>
<p>The &quot;dbh&quot; method returns a DBI::db object, or throws an exception on error.</p> <h3>begin</h3>
<pre>  CPANDB-&gt;begin;
</pre>
<p>The &quot;begin&quot; method indicates the start of a transaction.</p>
<p>In the same way that ORLite allows only a single connection, likewise it allows only a single application-wide transaction.</p>
<p>No indication is given as to whether you are currently in a transaction or not, all code should be written neutrally so that it works either way or doesn't need to care.</p>
<p>Returns true or throws an exception on error.</p> <h3>rollback</h3>
<p>The &quot;rollback&quot; method rolls back the current transaction. If called outside of a current transaction, it is accepted and treated as a null operation.</p>
<p>Once the rollback has been completed, the database connection falls back into auto-commit state. If you wish to immediately start another transaction, you will need to issue a separate -&gt;begin call.</p>
<p>If a transaction exists at END-time as the process exits, it will be automatically rolled back.</p>
<p>Returns true or throws an exception on error.</p> <h3>do</h3>
<pre>  CPANDB-&gt;do(
      'insert into table ( foo, bar ) values ( ?, ? )', {},
      \$foo_value,
      \$bar_value,
  );
</pre>
<p>The &quot;do&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectall_arrayref</h3>
<p>The &quot;selectall_arrayref&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectall_hashref</h3>
<p>The &quot;selectall_hashref&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectcol_arrayref</h3>
<p>The &quot;selectcol_arrayref&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectrow_array</h3>
<p>The &quot;selectrow_array&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectrow_arrayref</h3>
<p>The &quot;selectrow_arrayref&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>selectrow_hashref</h3>
<p>The &quot;selectrow_hashref&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction.</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p> <h3>prepare</h3>
<p>The &quot;prepare&quot; method is a direct wrapper around the equivalent DBI method, but applied to the appropriate locally-provided connection or transaction</p>
<p>It takes the same parameters and has the same return values and error behaviour.</p>
<p>In general though, you should try to avoid the use of your own prepared statements if possible, although this is only a recommendation and by no means prohibited.</p> <h3>pragma</h3>
<pre>  # Get the user_version for the schema
  my $version = CPANDB-&gt;pragma('user_version');
</pre>
<p>The &quot;pragma&quot; method provides a convenient method for fetching a pragma for a database. See the SQLite documentation for more details.</p> <h2>SUPPORT</h2>
<p><b>CPANDB</b> is based on ORLite.</p>
<p>Documentation created by ORLite::Pod 0.10.</p>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CPANDB&gt;</p>
<p>For other issues, contact the author.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 - 2012 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
