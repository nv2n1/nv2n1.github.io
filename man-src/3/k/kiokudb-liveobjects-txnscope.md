---
title: "KiokuDB::LiveObjects::TXNScope(3)"
name: "kiokudb-liveobjects-txnscope"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-liveobjects-txnscope/"
description: "KiokuDB::LiveObjects::TXNScope – Transaction scope."
---

<p>KiokuDB::LiveObjects::TXNScope – Transaction scope.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    $txn_scope = $live_objects-&gt;new_txn;
    $txn_scope-&gt;update_entries(@updated);
    $txn_scope-&gt;rollback;</code></pre><h2>DESCRIPTION</h2>
<p>This is an auxiliary class used by transaction scoping to roll back entries updated during a transaction when it is aborted.</p>
<p>This is used internally in &quot;txn_do&quot; in KiokuDB and should not need to be used directly.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>entries</dt> 
<dd>An ordered log of updated entries.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>update_entries</dt> 
<dd>Called by &quot;update_entries&quot; in KiokuDB::LiveObjects. Adds entries to &quot;entries&quot;.</dd> 
<dt>rollback</dt> 
<dd>Calls &quot;KiokuDB::LiveObjects/rollback_entries&quot; with all the recorded entries.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
