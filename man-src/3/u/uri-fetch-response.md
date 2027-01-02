---
title: "URI::Fetch::Response(3)"
name: "uri-fetch-response"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-fetch-response/"
description: "URI::Fetch::Response – Feed response for URI::Fetch"
---

<p>URI::Fetch::Response – Feed response for URI::Fetch</p> <h2>SYNOPSIS</h2>
<pre><code>    use URI::Fetch;
    my $res = URI::Fetch-&gt;fetch('http://example.com/atom.xml')
        or die URI::Fetch-&gt;errstr;
    print $res-&gt;content;</code></pre><h2>DESCRIPTION</h2>
<p><i>URI::Fetch::Response</i> encapsulates the response from fetching a feed using <i>URI::Fetch</i>.</p> <h2>USAGE</h2> <h3>$res-&gt;content</h3>
<p>The contents of the feed.</p> <h3>$res-&gt;uri</h3>
<p>The URI of the feed. If the feed was moved, this reflects the new URI; otherwise, it will match the URI that you passed to <i>fetch</i>.</p> <h3>$res-&gt;etag</h3>
<p>The ETag that was returned in the response, if any.</p> <h3>$res-&gt;last_modified</h3>
<p>The Last-Modified date (in seconds since the epoch) that was returned in the response, if any.</p> <h3>$res-&gt;status</h3>
<p>The status of the response, which will match one of the following enumerations:</p>
<ul> <li><b>URI::Fetch::URI_OK()</b></li> <li><b>URI::Fetch::URI_MOVED_PERMANENTLY()</b></li> <li><b>URI::Fetch::URI_GONE()</b></li> <li><b>URI::Fetch::URI_NOT_MODIFIED()</b></li>
</ul> <h3>$res-&gt;http_status</h3>
<p>The HTTP status code from the response.</p> <h3>$res-&gt;http_response</h3>
<p>The <i>HTTP::Response</i> object returned from the fetch.</p> <h3>$res-&gt;is_success</h3> <h3>$res-&gt;is_redirect</h3> <h3>$res-&gt;is_error</h3>
<p>Wrappers around the &quot;$res-&gt;response&quot; methods of the same name, for convenience.</p>
<p><b>Note:</b> there is one difference from the behaviour of HTTP::Response. If you are using a cache and get a 304 response, but the data is retrieved from the cache, then &quot;is_success&quot; will return true, because &quot;res-&gt;content&quot; is usable.</p> <h3>$res-&gt;content_type</h3>
<p>The Content-Type header from the response.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Please see the <i>URI::Fetch</i> manpage for author, copyright, and license information.</p>
