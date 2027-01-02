---
title: "Search::Xapian::MultiValueSorter(3)"
name: "search-xapian-multivaluesorter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-multivaluesorter/"
description: "Search::Xapian::MultiValueSorter – allows sorting by a several values."
---

<p>Search::Xapian::MultiValueSorter – allows sorting by a several values.</p> <h2>DESCRIPTION</h2>
<p>Results are ordered by the first value. In the event of a tie, the second is used. If this is the same for both, the third is used, and so on.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Search::Xapian;
  my $db = new Search::Xapian::Database("/path/to/db");
  my $enq = new Search::Xapian::Enquire($db);
  my $sorter = new Search::Xapian::MultiValueSorter(1, 3, 5);
  $enq-&gt;set_sort_by_key($sorter);</code></pre><h2>METHODS</h2>
<dl> 
<dt>new [&lt;value&gt;...]</dt> 
<dd>Construct and add the values listed.</dd> 
<dt>add &lt;value&gt; [&lt;forward&gt;]</dt> 
<dd>Add another value to sort on. By default, values sort forwards, unless forward is specified and is false.</dd>
</dl> <h2>REFERENCE</h2>
<pre>  https://xapian.org/docs/sourcedoc/html/classXapian_1_1MultiValueSorter.html
</pre>
