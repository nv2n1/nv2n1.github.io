---
title: "WebService::ILS::RecordedBooks(3)"
name: "webservice-ils-recordedbooks"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-ils-recordedbooks/"
description: "WebService::ILS::RecordedBooks – WebService::ILS module for RecordedBooks services"
---

<p>WebService::ILS::RecordedBooks – WebService::ILS module for RecordedBooks services</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::ILS::RecordedBooks::Partner;
    or
    use WebService::ILS::RecordedBooks::Patron;</code></pre><h2>DESCRIPTION</h2>
<p>WebService::ILS::RecordedBooks::Partner - services that use partner credentials, for any patron</p>
<p>WebService::ILS::RecordedBooks::PartnerPatron - same as above, except it operates on a single patron account</p>
<p>WebService::ILS::RecordedBooks::Patron - services that use individual patron credentials, in addition to partner credentials</p>
<p>WebService::ILS::RecordedBooks::PartnerPatron is preferred over WebService::ILS::RecordedBooks::Patron because the later requires patron credentials - username and password. However, if you do not know patron's email or RecordedBooks id (barcode) you are stuck with Patron interface.</p>
<p>See WebService::ILS</p> <h2>CONSTRUCTOR</h2> <h3>new (%params_hash or $params_hashref)</h3>
<p><i>Additional constructor params:</i></p>
<dl> 
<dt>&quot;ssl&quot; =&gt; if set to true use https</dt> 
 
<dt>&quot;domain&quot; =&gt; RecordedBooks domain for title url</dt> 

</dl>
<p>&quot;client_id&quot; is either RecordedBooks id (barcode) or email</p>
<p>&quot;domain&quot; if set is either &quot;whatever.rbdigital.com&quot; or &quot;whatever&quot;, in which case rbdigital.com is appended.</p> <h2>DISCOVERY METHODS</h2> <h3>facets ()</h3>
<p><i>Returns a hashref of facet =&gt; [values]</i></p> <h3>search ($params_hashref)</h3>
<p><i>Additional input params:</i></p>
<dl> 
<dt>&quot;facets&quot; =&gt; a hashref of facet values</dt> 

</dl> <h3>named_query_search ($query, $media)</h3>
<pre>  See C&lt;native_named_query_search()&gt; below for $query, $media
</pre> <h3>facet_search ($facets)</h3>
<pre>  See C&lt;native_facet_search()&gt; below for $facets
</pre> <h2>CIRCULATION METHOD SPECIFICS</h2>
<p>Differences to general WebService::ILS interface</p> <h3>holds ()</h3> <h3>place_hold ($isbn)</h3> <h3>remove_hold ($isbn)</h3> <h3>checkouts ()</h3> <h3>checkout ($isbn, $days)</h3> <h3>renew ($isbn)</h3> <h3>return ($isbn)</h3> <h2>NATIVE METHODS</h2> <h3>native_search ($params_hashref)</h3>
<p>See &lt;https://developer.overdrive.com/apis/search&gt;</p> <h3>native_named_query_search ($query, $media)</h3>
<pre>  $query can be one of 'bestsellers', 'most-popular', 'newly-added'
  $media can be 'eaudio' or 'ebook'
</pre> <h3>native_facet_search ($facets)</h3>
<pre>  $facets can be either:
  * a hashref of facet =&gt; [values],
  * an arrayref of values
  * a single value
</pre> <h3>native_item ($isbn)</h3> <h3>native_item_summary ($isbn)</h3>
<p><i>Returns subset of item fields, with addition of summary field</i></p> <h3>native_holds ()</h3>
<p>See &lt;http://developer.rbdigital.com/endpoints/title-holds&gt;</p> <h3>native_checkouts ()</h3> <h2>LICENSE</h2>
<p>Copyright (C) Catalyst IT NZ Ltd Copyright (C) Bywater Solutions</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Srdjan JankoviX &lt;srdjan@catalyst.net.nz&gt;</p>
