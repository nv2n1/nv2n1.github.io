---
title: "Class::DBI::Iterator(3)"
name: "class-dbi-iterator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-iterator/"
description: "Class::DBI::Iterator – Iterate over Class::DBI search results"
---

<p>Class::DBI::Iterator – Iterate over Class::DBI search results</p> <h2>SYNOPSIS</h2>
<pre><code>        my $it = My::Class-&gt;search(foo =&gt; 'bar');
        my $results = $it-&gt;count;
        my $first_result = $it-&gt;first;
        while ($it-&gt;next) { ... }
        my @slice = $it-&gt;slice(10,19);
        my $slice = $it-&gt;slice(10,19);
        $it-&gt;reset;
        $it-&gt;delete_all;</code></pre><h2>DESCRIPTION</h2>
<p>Any Class::DBI search (including a has_many method) which returns multiple objects can be made to return an iterator instead simply by executing the search in scalar context.</p>
<p>Then, rather than having to fetch all the results at the same time, you can fetch them one at a time, potentially saving a considerable amount of processing time and memory.</p> <h2>CAVEAT</h2>
<p>Note that there is no provision for the data changing (or even being deleted) in the database inbetween performing the search and retrieving the next result.</p>
