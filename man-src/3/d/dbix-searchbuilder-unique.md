---
title: "DBIx::SearchBuilder::Unique(3)"
name: "dbix-searchbuilder-unique"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-unique/"
description: "DBIx::SearchBuilder::Unique – Ensure uniqueness of records in a collection"
---

<p>DBIx::SearchBuilder::Unique – Ensure uniqueness of records in a collection</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo::Collection;
    use base 'DBIx::SearchBuilder';
    use DBIx::SearchBuilder::Unique; # mixin
    my $collection = Foo::Collection-&gt;New();
    $collection-&gt;SetupComplicatedJoins;
    $collection-&gt;OrderByMagic;
    while (my $thing = $collection-&gt;Next) {
        # $thing is going to be distinct
    }</code></pre><h2>DESCRIPTION</h2>
<p>Currently, DBIx::SearchBuilder makes exceptions for databases which cannot handle both &quot;SELECT DISTINCT&quot; and ordering in the same statement; it drops the &quot;DISTINCT&quot; requirement. This, of course, means that you can get the same row twice, which you might not want. If that's the case, use this module as a mix-in, and it will provide you with an &quot;AddRecord&quot; method which ensures that a record will not appear twice in the same search.</p>
