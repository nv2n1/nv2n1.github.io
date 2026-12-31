---

title: "xapian-check(1)"
name: "xapian-check"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xapian-check/"
description: "xapian-check – Check the consistency of a database or table"
---

<p>xapian-check – Check the consistency of a database or table</p> <h2>SYNOPSIS</h2>
<pre><code>xapian-check DATABASE_DIRECTORY|PATH_TO_BTREE [[F][t][f][b][v][+]]</code></pre><h2>DESCRIPTION</h2>
<p>xapian-check - Check the consistency of a database or table</p>
<p>If a whole database is checked, then additional cross-checks between the tables are performed.</p> <h3>The btree(s) is/are always checked - control the output verbosity with:</h3>
<dl> 
 
<dd>F = attempt to fix a broken database (implemented for chert currently) t = short tree printing f = full tree printing b = show free blocks v = show stats about B-tree (default) + = same as tbv e.g. xapian-check <i>/var/lib/xapian/data/default</i></dd> 
 
<dd>xapian-check <i>/var/lib/xapian/data/default/postlist</i> fbv</dd>
</dl>
