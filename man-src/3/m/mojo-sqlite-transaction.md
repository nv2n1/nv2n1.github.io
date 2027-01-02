---
title: "Mojo::SQLite::Transaction(3)"
name: "mojo-sqlite-transaction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-sqlite-transaction/"
description: "Mojo::SQLite::Transaction – Transaction"
---

<p>Mojo::SQLite::Transaction – Transaction</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::SQLite::Transaction;
  my $tx = Mojo::SQLite::Transaction-&gt;new(db =&gt; $db);
  $tx-&gt;commit;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::SQLite::Transaction is a scope guard for DBD::SQLite transactions used by Mojo::SQLite::Database.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::SQLite::Transaction implements the following attributes.</p> <h3>db</h3>
<pre>  my $db = $tx-&gt;db;
  $tx    = $tx-&gt;db(Mojo::SQLite::Database-&gt;new);
</pre>
<p>Mojo::SQLite::Database object this transaction belongs to. Note that this attribute is weakened.</p> <h2>METHODS</h2>
<p>Mojo::SQLite::Transaction inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>new</h3>
<pre>  my $tx = Mojo::SQLite::Transaction-&gt;new;
  my $tx = Mojo::SQLite::Transaction-&gt;new(db =&gt; Mojo::SQLite::Database-&gt;new);
  my $tx = Mojo::SQLite::Transaction-&gt;new({db =&gt; Mojo::SQLite::Database-&gt;new});
</pre>
<p>Construct a new Mojo::SQLite::Transaction object.</p> <h3>commit</h3>
<pre>  $tx-&gt;commit;
</pre>
<p>Commit transaction.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Mojo::SQLite</p>
