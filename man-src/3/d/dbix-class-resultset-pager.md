---
title: "DBIx::Class::ResultSet::Pager(3)"
name: "dbix-class-resultset-pager"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-resultset-pager/"
description: "DBIx::Class::ResultSet::Pager – help when paging through sets of results"
---

<p>DBIx::Class::ResultSet::Pager – help when paging through sets of results</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::Class::ResultSet::Pager;
  my $page = DBIx::Class::ResultSet::Pager-&gt;new();
  $page-&gt;total_entries($total_entries);
  $page-&gt;entries_per_page($entries_per_page);
  $page-&gt;current_page($current_page);
  print "         First page: ", $page-&gt;first_page, "\n";
  print "          Last page: ", $page-&gt;last_page, "\n";
  print "First entry on page: ", $page-&gt;first, "\n";
  print " Last entry on page: ", $page-&gt;last, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module is a near-verbatim copy of Data::Page 2.02 <br/> &lt;https://metacpan.org/pod/release/LBROCARD/Data-Page-2.02/lib/Data/Page.pm&gt;, which remained unchanged on CPAN from late 2009 through late 2019. The only differences are dropping a number of accessor generators in lieu of direct method implementations, and the incorporation of the lazily evaluated &quot;total_entries&quot; which was the only part originally provided by DBIx::Class::ResultSet::Pager. This module passes the entire contemporary test suite of Data::Page unmodified.</p>
<p><b>WHAT FOLLOWS IS A VERBATIM COPY OF Data::Page's 2.02 DOCUMENTATION</b></p>
<p>When searching through large amounts of data, it is often the case that a result set is returned that is larger than we want to display on one page. This results in wanting to page through various pages of data. The maths behind this is unfortunately fiddly, hence this module.</p>
<p>The main concept is that you pass in the number of total entries, the number of entries per page, and the current page number. You can then call methods to find out how many pages of information there are, and what number the first and last entries on the current page really are.</p>
<p>For example, say we wished to page through the integers from 1 to 100 with 20 entries per page. The first page would consist of 1-20, the second page from 21-40, the third page from 41-60, the fourth page from 61-80 and the fifth page from 81-100. This module would help you work this out.</p> <h2>METHODS</h2> <h3>new</h3>
<p>This is the constructor, which takes no arguments.</p>

<pre>  my $page = DBIx::Class::ResultSet::Pager-&gt;new();
</pre>
<p>There is also an old, deprecated constructor, which currently takes two mandatory arguments, the total number of entries and the number of entries per page. It also optionally takes the current page number:</p>

<pre>  my $page = DBIx::Class::ResultSet::Pager-&gt;new($total_entries, $entries_per_page, $current_page);
</pre> <h3>total_entries</h3>
<p>This method get or sets the total number of entries:</p>

<pre>  print &quot;Entries:&quot;, $page-&gt;total_entries, &quot;\n&quot;;
</pre> <h3>entries_per_page</h3>
<p>This method gets or sets the total number of entries per page (which defaults to 10):</p>

<pre>  print &quot;Per page:&quot;, $page-&gt;entries_per_page, &quot;\n&quot;;
</pre> <h3>current_page</h3>
<p>This method gets or sets the current page number (which defaults to 1):</p>

<pre>  print &quot;Page: &quot;, $page-&gt;current_page, &quot;\n&quot;;
</pre> <h3>entries_on_this_page</h3>
<p>This methods returns the number of entries on the current page:</p>

<pre>  print &quot;There are &quot;, $page-&gt;entries_on_this_page, &quot; entries displayed\n&quot;;
</pre> <h3>first_page</h3>
<p>This method returns the first page. This is put in for reasons of symmetry with last_page, as it always returns 1:</p>

<pre>  print &quot;Pages range from: &quot;, $page-&gt;first_page, &quot;\n&quot;;
</pre> <h3>last_page</h3>
<p>This method returns the total number of pages of information:</p>

<pre>  print &quot;Pages range to: &quot;, $page-&gt;last_page, &quot;\n&quot;;
</pre> <h3>first</h3>
<p>This method returns the number of the first entry on the current page:</p>

<pre>  print &quot;Showing entries from: &quot;, $page-&gt;first, &quot;\n&quot;;
</pre> <h3>last</h3>
<p>This method returns the number of the last entry on the current page:</p>

<pre>  print &quot;Showing entries to: &quot;, $page-&gt;last, &quot;\n&quot;;
</pre> <h3>previous_page</h3>
<p>This method returns the previous page number, if one exists. Otherwise it returns undefined:</p>

<pre>  if ($page-&gt;previous_page) {
    print &quot;Previous page number: &quot;, $page-&gt;previous_page, &quot;\n&quot;;
  }
</pre> <h3>next_page</h3>
<p>This method returns the next page number, if one exists. Otherwise it returns undefined:</p>

<pre>  if ($page-&gt;next_page) {
    print &quot;Next page number: &quot;, $page-&gt;next_page, &quot;\n&quot;;
  }
</pre> <h3>splice</h3>
<p>This method takes in a listref, and returns only the values which are on the current page:</p>

<pre>  @visible_holidays = $page-&gt;splice(\@holidays);
</pre> <h3>skipped</h3>
<p>This method is useful paging through data in a database using SQL LIMIT clauses. It is simply $page-&gt;first - 1:</p>

<pre>  $sth = $dbh-&gt;prepare(
    q{SELECT * FROM table ORDER BY rec_date LIMIT ?, ?}
  );
  $sth-&gt;execute($page-&gt;skipped, $page-&gt;entries_per_page);
</pre> <h3>change_entries_per_page</h3>
<p>This method changes the number of entries per page and the current page number such that the first item on the current page will be present on the new page.</p>

<pre> $page-&gt;total_entries(50);
 $page-&gt;entries_per_page(20);
 $page-&gt;current_page(3);
 print $page-&gt;first; # 41
 $page-&gt;change_entries_per_page(30);
 print $page-&gt;current_page; # 2 - the page that item 41 will show in
</pre> <h2>NOTES</h2>
<p>It has been said before that this code is &quot;too simple&quot; for CPAN, but I must disagree. I have seen people write this kind of code over and over again and they always get it wrong. Perhaps now they will spend more time getting the rest of their code right...</p>
<p>Based on code originally by Leo Lapworth, with many changes added by by Leon Brocard &lt;acme@astray.com&gt;, and few enhancements by James Laver (ELPENGUIN)</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
