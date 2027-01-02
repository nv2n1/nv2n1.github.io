---
title: "Wiki::Toolkit::Store::MySQL(3)"
name: "wiki-toolkit-store-mysql"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-store-mysql/"
description: "Wiki::Toolkit::Store::MySQL – MySQL storage backend for Wiki::Toolkit"
---

<p>Wiki::Toolkit::Store::MySQL – MySQL storage backend for Wiki::Toolkit</p> <h2>REQUIRES</h2>
<p>Subclasses Wiki::Toolkit::Store::Database.</p> <h2>SYNOPSIS</h2>
<pre><code>See Wiki::Toolkit::Store::Database</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>check_and_write_node</b></dt> 
<dd> <pre>  $store-&gt;check_and_write_node( node     =&gt; $node,
                checksum =&gt; $checksum,
                                %other_args );
    </pre> <p>Locks the node, verifies the checksum, calls &quot;write_node_post_locking&quot; with all supplied arguments, unlocks the node. Returns the version of the updated node on successful writing, 0 if checksum doesn't match, -1 if the change was not applied, croaks on error.</p> <p>Note: Uses MySQL's user level locking, so any locks are released when the database handle disconnects. Doing it like this because I can't seem to get it to work properly with transactions.</p> </dd>
</dl>
