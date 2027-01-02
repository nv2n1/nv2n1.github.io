---
title: "Class::DBI::Pager(3)"
name: "class-dbi-pager"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-pager/"
description: "Class::DBI::Pager – Pager utility for Class::DBI"
---

<p>Class::DBI::Pager – Pager utility for Class::DBI</p> <h2>SYNOPSIS</h2>
<pre><code>  package CD;
  use base qw(Class::DBI);
  __PACKAGE__-&gt;set_db(...);
  use Class::DBI::Pager;        # just use it
  # then, in client code!
  package main;
  use CD;
  my $pager = CD-&gt;pager(20, 1);     # ($items_per_page, $current_page)
  my @disks = $pager-&gt;retrieve_all;</code></pre><h2>DESCRIPTION</h2>
<p>Class::DBI::Pager is a plugin for Class::DBI, which glues Data::Page with Class::DBI. This module reduces your work a lot, for example when you have to do something like:</p>

<pre>  * retrieve objects from a database
  * display objects with 20 items per page
</pre>
<p>In addition, your work will be reduced more, when you use Template-Toolkit as your templating engine. See &quot;EXAMPLE&quot; for details.</p> <h2>EXAMPLE</h2>
<pre>  # Controller: (MVC's C)
  my $query    = CGI-&gt;new;
  my $template = Template-&gt;new;
  my $pager    = Film-&gt;pager(20, $query-&gt;param('page') || 1);
  my $movies   = $pager-&gt;retrieve_all;
  $template-&gt;process($input, {
      movies =&gt; $movies,
      pager  =&gt; $pager,
  });
  # View: (MVC's V)
  Matched [% pager.total_entries %] items.
  [% WHILE (movie = movies.next) %]
  Title: [% movie.title | html %]
  [% END %]
  ### navigation like: [1] [2] [3]
  [% FOREACH num = [pager.first_page .. pager.last_page] %]
  [% IF num == pager.current_page %][[% num %]]
  [% ELSE %]&lt;a href=&quot;display?page=[% num %]&quot;&gt;[[% num %]]&lt;/a&gt;[% END %]
  [% END %]
  ### navigation like: prev 20 | next 20
  [% IF pager.previous_page %]
  &lt;a href=&quot;display?page=[% pager.previous_page %]&quot;&gt;
  prev [% pager.entries_per_page %]&lt;/a&gt; |
  [% END %]
  [% IF pager.next_page %]
  &lt;a href=&quot;display?page=[% pager.next_page %]&quot;&gt;
  next [% pager.entries_per_page %]&lt;/a&gt;
  [% END %]
</pre> <h2>NOTE / TODO</h2>
<p>This modules internally retrieves itertors, then creates &quot;Data::Page&quot; object for paging utility. Using SQL clauses &quot;LIMIT&quot; and/or &quot;OFFSET&quot; with &quot;DBIx::Pager&quot; might be more memory efficient.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>Original idea by Tomohiro Ikebe &lt;ikebe@cpan.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Class::DBI, Data::Page</p>
