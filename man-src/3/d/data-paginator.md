---
title: "Data::Paginator(3)"
name: "data-paginator"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-paginator/"
description: "Data::Paginator – Pagination with Moose"
---

<p>Data::Paginator – Pagination with Moose</p> <h2>VERSION</h2>
<p>version 0.08</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Paginator;
    my $pager = Data::Paginator-&gt;new(
        current_page =&gt; 1,
        entries_per_page =&gt; 10,
        total_entries =&gt; 100,
    );
    print "First page: ".$pager-&gt;first_page."\n";
    print "Last page: ".$pager-&gt;last_page."\n";
    print "First entry on page: ".$pager-&gt;first."\n";
    print "Last entry on page: ".$pager-&gt;last."\n";</code></pre><h2>DESCRIPTION</h2>
<p>This is yet another pagination module. It only exists because none of the other pager modules are written using Moose. Sometimes there is a Moose feature – MooseX::Storage, in my case – that you need. It's a pain when you can't use it with an existing module. This module aims to be completely compatible with the venerable Data::Page. In fact, it's a pretty blatant copy of Data::Page, lifting code from some of it's methods.</p> <h2>SETS</h2>
<p>This module provides behavior compatible with Data::PageSet, allowing you to break your pagination into sets. For example, if you have a large number of pages to show and would like to allow the user to 'jump' X pages at a time, you can set the &quot;pages_per_set&quot; attribute to X and populate the links in your pagination control with the values from &quot;previous_set&quot; and &quot;next_set&quot;.</p> <h2>ATTRIBUTES</h2> <h3>current_page</h3>
<p>The current page. Defaults to 1. If you set this value to to a page number lesser than or greater than the range of the pager, then 1 or the last_page will be returned instead. It is safe to pass this numbers like -1000 or 1000 when there are only 3 pages.</p> <h3>entries_per_page</h3>
<p>The number of entries per page, required at instantiation.</p> <h3>last_page</h3>
<p>Returns the number of the last page. Lazily computed, so do not set.</p> <h3>next_set</h3>
<p>Returns the number of the next set or undefined if there is no next.</p> <h3>pages_per_set</h3>
<p>If you have a large number of pages to show and would like to allow the user to 'jump' X pages at a time, you can set the &quot;pages_per_set&quot; attribute to X and populate the links in your pagination control with the values from &quot;previous_set&quot; and &quot;next_set&quot;.</p> <h3>previous_set</h3>
<p>Returns the set number of the previous set or undefined if there is no previous set.</p> <h3>total_entries</h3>
<p>The total number of entries this pager is covering. Required at instantiation.</p> <h3>first</h3>
<p>Returns the number of the first entry on the current page.</p> <h3>first_page</h3>
<p>Always returns 1.</p> <h2>METHODS</h2> <h3>entries_on_this_page</h3>
<p>Returns the number of entries on this page.</p> <h3>first_set</h3>
<p>Returns 1 if this Paginator has pages_per_set. Otherwise returns undef.</p> <h3>last</h3>
<p>Returns the number of the last entry on the current page.</p> <h3>next_page</h3>
<p>Returns the page number of the next page if one exists, otherwise returns false.</p> <h3>page_for ($count)</h3>
<p>Returns the page number that the $count item appears on. Returns undef if $count is outside the bounds of this Paginator.</p> <h3>previous_page</h3>
<p>Returns the page number of the previous page if one exists, otherwise returns undef.</p> <h3>set_for $page</h3>
<p>Returns the set number of the specified page. Returns undef if the page exceeds the bounds of the Paginator.</p> <h3>splice</h3>
<p>Takes in an arrayref and returns only the values which are on the current page.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Léon Brocard and his work on Data::Page.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
