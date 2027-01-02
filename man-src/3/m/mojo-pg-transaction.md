---
title: "Mojo::Pg::Transaction(3)"
name: "mojo-pg-transaction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-pg-transaction/"
description: "Mojo::Pg::Transaction – Transaction"
---

<p>Mojo::Pg::Transaction – Transaction</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Pg::Transaction;
  my $tx = Mojo::Pg::Transaction-&gt;new(db =&gt; $db);
  $tx-&gt;commit;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Pg::Transaction is a scope guard for DBD::Pg transactions used by Mojo::Pg::Database.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Pg::Transaction implements the following attributes.</p> <h3>db</h3>
<pre>  my $db = $tx-&gt;db;
  $tx    = $tx-&gt;db(Mojo::Pg::Database-&gt;new);
</pre>
<p>Mojo::Pg::Database object this transaction belongs to. Note that this attribute is weakened.</p> <h2>METHODS</h2>
<p>Mojo::Pg::Transaction inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>commit</h3>
<pre>  $tx-&gt;commit;
</pre>
<p>Commit transaction.</p> <h3>new</h3>
<pre>  my $tx = Mojo::Pg::Transaction-&gt;new;
  my $tx = Mojo::Pg::Transaction-&gt;new(db =&gt; Mojo::Pg::Database-&gt;new);
  my $tx = Mojo::Pg::Transaction-&gt;new({db =&gt; Mojo::Pg::Database-&gt;new});
</pre>
<p>Construct a new Mojo::Pg::Transaction object.</p> <h2>SEE ALSO</h2>
<p>Mojo::Pg, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
