---
title: "WebService::ILS::RecordedBooks::Partner(3)"
name: "webservice-ils-recordedbooks-partner"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-ils-recordedbooks-partner/"
description: "WebService::ILS::RecordedBooks::Partner – RecordedBooks partner API"
---

<p>WebService::ILS::RecordedBooks::Partner – RecordedBooks partner API</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::ILS::RecordedBooks::Partner;</code></pre><h2>DESCRIPTION</h2>
<p>WebService::ILS::RecordedBooks::Partner - services that use trusted partner credentials</p>
<p>See WebService::ILS::RecordedBooks</p> <h2>DISCOVERY METHODS</h2> <h3>facet_search ($facets)</h3>
<pre>  See C&lt;native_facet_search()&gt; below for $facets
</pre> <h3>named_query_search ($query, $media)</h3>
<pre>  See C&lt;native_named_query_search()&gt; below for $query, $media
</pre> <h2>CIRCULATION METHOD SPECIFICS</h2>
<p>Differences to general WebService::ILS interface</p> <h3>patron_id ($email_or_id)</h3> <h3>holds ($patron_id)</h3> <h3>place_hold ($patron_id, $isbn)</h3> <h3>checkouts ($patron_id)</h3> <h3>checkout ($patron_id, $isbn)</h3> <h3>renew ($patron_id, $isbn)</h3> <h3>return ($patron_id, $isbn)</h3> <h2>NATIVE METHODS</h2> <h3>native_quick_search ($query, $category)</h3>
<pre>  $category can be one of 'all', 'title', 'author', or  'narrator';
    optional, defaults to 'all'
</pre> <h3>native_facet_search ($facets)</h3>
<pre>  $facets can be either:
  * a hashref of facet =&gt; [values],
  * an arrayref of values
  * a single value
</pre> <h3>native_named_query_search ($query, $media)</h3>
<pre>  $query can be one of 'bestsellers', 'most-popular', 'newly-added'
  $media can be 'eaudio' or 'ebook'
</pre> <h3>native_patron ($email_or_id)</h3> <h2>LICENSE</h2>
<p>Copyright (C) Catalyst IT NZ Ltd Copyright (C) Bywater Solutions</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Srdjan JankoviX &lt;srdjan@catalyst.net.nz&gt;</p>
