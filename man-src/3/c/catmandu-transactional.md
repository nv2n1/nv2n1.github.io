---
title: "Catmandu::Transactional(3)"
name: "catmandu-transactional"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-transactional/"
description: "Catmandu::Transactional – Optional role for transactional stores"
---

<p>Catmandu::Transactional – Optional role for transactional stores</p> <h2>SYNOPSIS</h2>
<pre><code>    # bag will be untouched
    my $store-&gt;transaction(sub {
        $store-&gt;bag('books')-&gt;add({title =&gt; 'Time must have a stop'});
        die;
    });</code></pre><h2>METHODS</h2> <h3>transaction($sub)</h3>
<p>&quot;transaction&quot; takes a coderef that will be executed in the context of a transaction. If an error is thrown, the transaction will rollback. If the code executes successfully, the transaction will be committed. There is no support for nested transactions, nested calls to &quot;transaction&quot; will simply be subsumed by their parent transaction.</p>
