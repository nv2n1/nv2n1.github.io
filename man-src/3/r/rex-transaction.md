---
title: "Rex::Transaction(3)"
name: "rex-transaction"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-transaction/"
description: "Rex::Transaction – Transaction support"
---

<p>Rex::Transaction – Transaction support</p> <h2>DESCRIPTION</h2>
<p>With this module you can define transactions and rollback scenarios on failure.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Transaction;
 task 'do-something', 'server01', sub {
   transaction {
     on_rollback {
       rmdir '/tmp/mydata';
     };
     mkdir '/tmp/mydata';
     upload 'files/myapp.tar.gz', '/tmp/mydata';
     run 'tar xzf myapp.tar.gz -C /tmp/mydata';
     if ( $? != 0 ) { die('Error extracting myapp.tar.gz'); }
   };
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>transaction($codeRef)</h3>
<p>Start a transaction for $codeRef. If $codeRef dies, Rex will run the on_rollback &lt;https://metacpan.org/pod/Rex::Transaction#on_rollback&gt; code to roll back the transaction.</p>

<pre> task 'deploy', group =&gt; 'frontend', sub {
   on_rollback {
     rmdir '...';
   };
   deploy 'myapp.tar.gz';
 };
 task 'restart_server', group =&gt; 'frontend', sub {
   service apache2 =&gt; 'restart';
 };
 task 'all', group =&gt; 'frontend', sub {
   transaction {
     do_task [qw/deploy restart_server/];
   };
 };
</pre> <h3>on_rollback($codeRef)</h3>
<p>This will execute $codeRef if a step in the transaction &lt;https://metacpan.org/pod/Rex::Transaction#transaction&gt; fails.</p>
