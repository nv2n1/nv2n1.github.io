---
title: "Jifty::DBI::Collection::Unique(3)"
name: "jifty-dbi-collection-unique"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-collection-unique/"
description: "Jifty::DBI::Collection::Unique – Ensure uniqueness of records in a collection"
---

<h3>add_record</h3>
<p>Overrides add_record to ensure uniqueness.</p> <h2>NAME</h2>
<p>Jifty::DBI::Collection::Unique - Ensure uniqueness of records in a collection</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo::Collection;
    use base 'Jifty::DBI::Collection';
    use Jifty::DBI::Collection::Unique; # mixin
    my $collection = Foo::Collection-&gt;New();
    $collection-&gt;SetupComplicatedJoins;
    $collection-&gt;OrderByMagic;
    
    while (my $thing = $collection-&gt;Next) {
        # $thing is going to be distinct
    }</code></pre><h2>DESCRIPTION</h2>
<p>Currently, Jifty::DBI makes exceptions for databases which cannot handle both &quot;SELECT DISTINCT&quot; and ordering in the same statement; it drops the &quot;DISTINCT&quot; requirement. This, of course, means that you can get the same row twice, which you might not want. If that's the case, use this module as a mix-in, and it will provide you with an &quot;AddRecord&quot; method which ensures that a record will not appear twice in the same search.</p> <h2>AUTHOR</h2>
<p>Simon Cozens.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 Best Practical Solutions, LLC</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
