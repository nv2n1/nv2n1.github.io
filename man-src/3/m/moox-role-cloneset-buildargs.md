---
title: "MooX::Role::CloneSet::BuildArgs(3)"
name: "moox-role-cloneset-buildargs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-role-cloneset-buildargs/"
description: "MooX::Role::CloneSet::BuildArgs – create updated copies of truly immutable objects"
---

<p>MooX::Role::CloneSet::BuildArgs – create updated copies of truly immutable objects</p> <h2>SYNOPSIS</h2>
<pre><code>    package Someone;
    use Moo;
    with 'MooX::Role::CloneSet::BuildArgs';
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
<p>&quot;MooX::Role::CloneSet::BuildArgs&quot; is a role very similar to &quot;MooX::Role::CloneSet&quot;; the only difference is that its cset() method does not try to obtain the current values of the object's attributes, but uses the ones the object was constructed with (using &quot;MooX::BuildArgs&quot;).</p> <h2>METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>cset(field =&gt; value, ...) <p>Shallowly clone the object, making the specified changes to its attributes.</p> <p>Note that this method obtains the names and values of the object's attributes by using the build_args() method from &quot;MooX::BuildArgs&quot;; thus, it really depends on the fact that none of the attributes has had its value changed since the object was constructed.</p> </dd>
</dl> <h2>LICENSE</h2>
<p>SPDX-FileCopyrightText: Peter Pentchev &lt;roam@ringlet.net&gt; SPDX-License-Identifier: Artistic-2.0</p> <h2>AUTHOR</h2>
<p>Peter Pentchev &lt;roam@ringlet.net&gt;</p>
