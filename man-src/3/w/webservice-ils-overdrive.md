---
title: "WebService::ILS::OverDrive(3)"
name: "webservice-ils-overdrive"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-ils-overdrive/"
description: "WebService::ILS::OverDrive – WebService::ILS module for OverDrive services"
---

<p>WebService::ILS::OverDrive – WebService::ILS module for OverDrive services</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::ILS::OverDrive::Library;
    or
    use WebService::ILS::OverDrive::Patron;</code></pre><h2>DESCRIPTION</h2>
<p>WebService::ILS::OverDrive::Library - anonymous discovery services - no individual user credentials required</p>
<p>WebService::ILS::OverDrive::Patron - discovery and circulation services that require individual user credentials</p>
<p>See WebService::ILS</p> <h2>CONSTRUCTOR</h2> <h3>new (%params_hash or $params_hashref)</h3>
<p><i>Additional constructor params:</i></p>
<dl> 
<dt>&quot;test&quot; =&gt; if set to true use OverDrive test API urls</dt> 

</dl> <h2>DISCOVERY METHODS</h2> <h3>search ($params_hashref)</h3>
<p><i>Additional input params:</i></p>
<dl> 
<dt>&quot;no_details&quot; =&gt; if true, no metadata calls will be made for result items;</dt> 
<dd>only id, title, rating and media will be available</dd>
</dl> <h2>NATIVE METHODS</h2> <h3>native_search ($params_hashref)</h3>
<p>See &lt;https://developer.overdrive.com/apis/search&gt;</p> <h3>native_search_[next|prev|first|last] ($data_as returned_by_native_search*)</h3>
<p>For iterating through search result pages. Each native_search_*() method accepts record returned by any native_search*() method as input.</p>
<p>Example:</p>

<pre>    my $res = $od-&gt;native_search({q =&gt; &quot;Dogs&quot;});
    while ($res) {
        do_something($res);
        $res = $od-&gt;native_search_next($res);
    }
    or
    my $res = $od-&gt;native_search({q =&gt; &quot;Dogs&quot;});
    my $last = $od-&gt;native_search_last($res);
    my $next_to_last = $od-&gt;native_search_prev($last);
    my $first = $od-&gt;native_search_first($next_to_last)
    # Same as $od-&gt;native_search_first($last)
    # Same as $res
</pre> <h3>native_item_metadata ($item_data as returned by native_search*)</h3> <h3>native_item_availability ($item_data as returned by native_search*)</h3>
<p>Example:</p>

<pre>    my $res = $od-&gt;native_search({q =&gt; &quot;Dogs&quot;});
    foreach (@{ $res-&gt;{products} }) {
        my $meta = $od-&gt;native_item_metadata($_);
        my $availability = $od-&gt;native_item_availability($_);
        ...
    }
</pre> <h2>LICENSE</h2>
<p>Copyright (C) Catalyst IT NZ Ltd Copyright (C) Bywater Solutions</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Srdjan JankoviX &lt;srdjan@catalyst.net.nz&gt;</p>
