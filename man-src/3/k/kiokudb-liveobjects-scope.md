---
title: "KiokuDB::LiveObjects::Scope(3)"
name: "kiokudb-liveobjects-scope"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-liveobjects-scope/"
description: "KiokuDB::LiveObjects::Scope – Scope helper object"
---

<p>KiokuDB::LiveObjects::Scope – Scope helper object</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    {
        my $scope = $dir-&gt;new_scope;
        ... do work on $dir ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>Live object scopes exist in order to ensure objects don't die too soon if the only other references to them are weak.</p>
<p>When scopes are destroyed the refcounts of the objects they refer to go down, and the parent scope is replaced in the live object set.</p> <h2>METHODS</h2>
<dl> 
<dt>push</dt> 
<dd>Adds objects or entries, increasing their reference count.</dd> 
<dt>clear</dt> 
<dd>Clears the objects from the scope object.</dd> 
<dt>detach</dt> 
<dd>Marks this scope as no longer the &quot;current&quot; live object scope, if it is the current one. <p>This allows keeping branching of scopes, which can be useful under long running applications.</p> </dd> 
<dt>remove</dt> 
<dd>Effectively kills the scope by clearing it and removing it from the live object set.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
