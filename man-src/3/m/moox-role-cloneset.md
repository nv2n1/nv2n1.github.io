---
title: "MooX::Role::CloneSet(3)"
name: "moox-role-cloneset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-role-cloneset/"
description: "MooX::Role::CloneSet – create updated copies of immutable objects"
---

<p>MooX::Role::CloneSet – create updated copies of immutable objects</p> <h2>SYNOPSIS</h2>
<pre><code>    package Someone;
    use Moo;
    with 'MooX::Role::CloneSet';
    has name =&gt; (
        is =&gt; 'ro',
    );
    has race =&gt; (
        is =&gt; 'ro',
    );
    package main;
    my $first = Someone-&gt;new(name =&gt; 'Drizzt', race =&gt; 'drow');
    my $hybrid = $first-&gt;cset(race =&gt; 'dwarf');
    my $final = $weird-&gt;cset(name =&gt; 'Catti-brie', race =&gt; 'human');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;MooX::Role::CloneSet&quot; is a role for immutable objects, providing an easy way to create a new object with some modified properties. It provides the cset() method that creates a new object with the specified changes, shallowly copying all the rest of the original object's properties.</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>cset(field =&gt; value, ...) <p>Shallowly clone the object, making the specified changes to its attributes.</p> <p>Note that this method obtains the names and values of the current attributes by dereferencing the object as a hash reference; since Moo does not provide metaclasses by default, it cannot really get to them in any other way. This will not work for parameters that declare an &quot;init_arg&quot;; see &quot;MooX::Role::CloneSet::BuildArgs&quot; for an alternative if using truly immutable objects.</p> </dd>
</dl> <h2>LICENSE</h2>
<p>SPDX-FileCopyrightText: Peter Pentchev &lt;roam@ringlet.net&gt; SPDX-License-Identifier: Artistic-2.0</p> <h2>AUTHOR</h2>
<p>Peter Pentchev &lt;roam@ringlet.net&gt;</p>
