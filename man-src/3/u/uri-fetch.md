---
title: "URI::Fetch(3)"
name: "uri-fetch"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-fetch/"
description: "URI::Fetch – Smart URI fetching/caching"
---

<p>URI::Fetch – Smart URI fetching/caching</p> <h2>SYNOPSIS</h2>
<pre><code>    use URI::Fetch;
    ## Simple fetch.
    my $res = URI::Fetch-&gt;fetch('http://example.com/atom.xml')
        or die URI::Fetch-&gt;errstr;
    do_something($res-&gt;content) if $res-&gt;is_success;
    ## Fetch using specified ETag and Last-Modified headers.
    $res = URI::Fetch-&gt;fetch('http://example.com/atom.xml',
            ETag =&gt; '123-ABC',
            LastModified =&gt; time - 3600,
    )
        or die URI::Fetch-&gt;errstr;
    ## Fetch using an on-disk cache that URI::Fetch manages for you.
    my $cache = Cache::File-&gt;new( cache_root =&gt; '/tmp/cache' );
    $res = URI::Fetch-&gt;fetch('http://example.com/atom.xml',
            Cache =&gt; $cache
    )
        or die URI::Fetch-&gt;errstr;</code></pre><h2>DESCRIPTION</h2>
<p><i>URI::Fetch</i> is a smart client for fetching HTTP pages, notably syndication feeds (RSS, Atom, and others), in an intelligent, bandwidth- and time-saving way. That means:</p>
<ul> <li>GZIP support <p>If you have <i>Compress::Zlib</i> installed, <i>URI::Fetch</i> will automatically try to download a compressed version of the content, saving bandwidth (and time).</p> </li> <li><i>Last-Modified</i> and <i>ETag</i> support <p>If you use a local cache (see the <i>Cache</i> parameter to <i>fetch</i>), <i>URI::Fetch</i> will keep track of the <i>Last-Modified</i> and <i>ETag</i> headers from the server, allowing you to only download pages that have been modified since the last time you checked.</p> </li> <li>Proper understanding of HTTP error codes <p>Certain HTTP error codes are special, particularly when fetching syndication feeds, and well-written clients should pay special attention to them. <i>URI::Fetch</i> can only do so much for you in this regard, but it gives you the tools to be a well-written client.</p> <p>The response from <i>fetch</i> gives you the raw HTTP response code, along with special handling of 4 codes:</p> </li>
</ul> <ul> <li>200 (OK) <p>Signals that the content of a page/feed was retrieved successfully.</p> </li> <li>301 (Moved Permanently) <p>Signals that a page/feed has moved permanently, and that your database of feeds should be updated to reflect the new URI.</p> </li> <li>304 (Not Modified) <p>Signals that a page/feed has not changed since it was last fetched.</p> </li> <li>410 (Gone) <p>Signals that a page/feed is gone and will never be coming back, so you should stop trying to fetch it.</p> </li>
</ul>  <h3>Change from 0.09</h3>
<p>If you make a request using a cache and get back a 304 response code (Not Modified), then if the content was returned from the cache, then &quot;is_success()&quot; will return true, and &quot;$response-&gt;content&quot; will contain the cached content.</p>
<p>I think this is the right behaviour, given the philosophy of &quot;URI::Fetch&quot;, but please let me (NEILB) know if you disagree.</p> <h2>USAGE</h2> <h3>URI::Fetch-&gt;fetch($uri, %param)</h3>
<p>Fetches a page identified by the URI <i></i><i>$uri</i><i></i>.</p>
<p>On success, returns a <i>URI::Fetch::Response</i> object; on failure, returns &quot;undef&quot;.</p>
<p><i></i><i>%param</i><i></i> can contain:</p>
<ul> <li>LastModified</li> <li>ETag <p><i>LastModified</i> and <i>ETag</i> can be supplied to force the server to only return the full page if it's changed since the last request. If you're writing your own feed client, this is recommended practice, because it limits both your bandwidth use and the server's.</p> <p>If you'd rather not have to store the <i>LastModified</i> time and <i>ETag</i> yourself, see the <i>Cache</i> parameter below (and the SYNOPSIS above).</p> </li> <li>Cache <p>If you'd like <i>URI::Fetch</i> to cache responses between requests, provide the <i>Cache</i> parameter with an object supporting the Cache API (e.g. <i>Cache::File</i>, <i>Cache::Memory</i>). Specifically, an object that supports &quot;$cache-&gt;get($key)&quot; and &quot;$cache-&gt;set($key, $value, $expires)&quot;.</p> <p>If supplied, <i>URI::Fetch</i> will store the page content, ETag, and last-modified time of the response in the cache, and will pull the content from the cache on subsequent requests if the page returns a Not-Modified response.</p> </li> <li>UserAgent <p>Optional. You may provide your own LWP::UserAgent instance. Look into LWPx::ParanoidUserAgent if you're fetching URLs given to you by possibly malicious parties.</p> </li> <li>NoNetwork <p>Optional. Controls the interaction between the cache and HTTP requests with If-Modified-Since/If-None-Match headers. Possible behaviors are:</p> </li>
</ul> <dl> 
<dt>false (default)</dt> 
<dd>If a page is in the cache, the origin HTTP server is always checked for a fresher copy with an If-Modified-Since and/or If-None-Match header.</dd> 
<dt>1</dt> 
<dd>If set to 1, the origin HTTP is never contacted, regardless of the page being in cache or not. If the page is missing from cache, the fetch method will return undef. If the page is in cache, that page will be returned, no matter how old it is. Note that setting this option means the URI::Fetch::Response object will never have the http_response member set.</dd> 
<dt>&quot;N&quot;, where N &gt; 1</dt> 
<dd>The origin HTTP server is not contacted <b>if</b> the page is in cache <b>and</b> the cached page was inserted in the last N seconds. If the cached copy is older than N seconds, a normal HTTP request (full or cache check) is done.</dd>
</dl> 
<ul> <li>ContentAlterHook <p>Optional. A subref that gets called with a scalar reference to your content so you can modify the content before it's returned and before it's put in cache.</p> <p>For instance, you may want to only cache the &lt;head&gt; section of an HTML document, or you may want to take a feed URL and cache only a pre-parsed version of it. If you modify the scalarref given to your hook and change it into a hashref, scalarref, or some blessed object, that same value will be returned to you later on not-modified responses.</p> </li> <li>CacheEntryGrep <p>Optional. A subref that gets called with the <i>URI::Fetch::Response</i> object about to be cached (with the contents already possibly transformed by your &quot;ContentAlterHook&quot;). If your subref returns true, the page goes into the cache. If false, it doesn't.</p> </li> <li>Freeze</li> <li>Thaw <p>Optional. Subrefs that get called to serialize and deserialize, respectively, the data that will be cached. The cached data should be assumed to be an arbitrary Perl data structure, containing (potentially) references to arrays, hashes, etc.</p> <p>Freeze should serialize the structure into a scalar; Thaw should deserialize the scalar into a data structure.</p> <p>By default, <i>Storable</i> will be used for freezing and thawing the cached data structure.</p> </li> <li>ForceResponse <p>Optional. A boolean that indicates a <i>URI::Fetch::Response</i> should be returned regardless of the HTTP status. By default &quot;undef&quot; is returned when a response is not a &quot;success&quot; (200 codes) or one of the recognized HTTP status codes listed above. The HTTP status message can then be retreived using the &quot;errstr&quot; method on the class.</p> </li>
</ul> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilbowers/URI-Fetch&gt;</p> <h2>LICENSE</h2>
<p><i>URI::Fetch</i> is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Except where otherwise noted, <i>URI::Fetch</i> is Copyright 2004 Benjamin Trott, ben+cpan@stupidfool.org. All rights reserved.</p>
<p>Currently maintained by Neil Bowers.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Tim Appnel</li> <li>Mario Domgoergen</li> <li>Karen Etheridge</li> <li>Brad Fitzpatrick</li> <li>Jason Hall</li> <li>Naoya Ito</li> <li>Tatsuhiko Miyagawa</li>
</ul>
