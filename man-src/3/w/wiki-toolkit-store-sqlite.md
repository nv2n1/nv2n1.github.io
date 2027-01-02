---
title: "Wiki::Toolkit::Store::SQLite(3)"
name: "wiki-toolkit-store-sqlite"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-store-sqlite/"
description: "Wiki::Toolkit::Store::SQLite – SQLite storage backend for Wiki::Toolkit"
---

<p>Wiki::Toolkit::Store::SQLite – SQLite storage backend for Wiki::Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>See Wiki::Toolkit::Store::Database</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $store = Wiki::Toolkit::Store::SQLite-&gt;new( dbname =&gt; &quot;wiki&quot; );
    </pre> <p>The dbname parameter is mandatory.</p> </dd> 
<dt><b>check_and_write_node</b></dt> 
<dd> <pre>  $store-&gt;check_and_write_node( node     =&gt; $node,
                checksum =&gt; $checksum,
                                %other_args );
    </pre> <p>Locks the node, verifies the checksum, calls &quot;write_node_post_locking&quot; with all supplied arguments, unlocks the node. Returns the version of the updated node on successful writing, 0 if checksum doesn't match, -1 if the change was not applied, croaks on error.</p> </dd>
</dl>
