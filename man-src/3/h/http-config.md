---
title: "HTTP::Config(3)"
name: "http-config"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-config/"
description: "HTTP::Config – Configuration for request and response objects"
---

<p>HTTP::Config – Configuration for request and response objects</p> <h2>VERSION</h2>
<p>version 7.04</p> <h2>SYNOPSIS</h2>
<pre><code> use HTTP::Config;
 my $c = HTTP::Config-&gt;new;
 $c-&gt;add(m_domain =&gt; ".example.com", m_scheme =&gt; "http", verbose =&gt; 1);
 
 use HTTP::Request;
 my $request = HTTP::Request-&gt;new(GET =&gt; "http://www.example.com");
 
 if (my @m = $c-&gt;matching($request)) {
    print "Yadayada\n" if $m[0]-&gt;{verbose};
 }</code></pre><h2>DESCRIPTION</h2>
<p>An &quot;HTTP::Config&quot; object is a list of entries that can be matched against request or request/response pairs. Its purpose is to hold configuration data that can be looked up given a request or response object.</p>
<p>Each configuration entry is a hash. Some keys specify matching to occur against attributes of request/response objects. Other keys can be used to hold user data.</p>
<p>The following methods are provided:</p>
<dl> 
<dt>$conf = HTTP::Config-&gt;new</dt> 
<dd>Constructs a new empty &quot;HTTP::Config&quot; object and returns it.</dd> 
<dt>$conf-&gt;entries</dt> 
<dd>Returns the list of entries in the configuration object. In scalar context returns the number of entries.</dd> 
<dt>$conf-&gt;empty</dt> 
<dd>Return true if there are no entries in the configuration object. This is just a shorthand for &quot;not $conf-&gt;entries&quot;.</dd> 
<dt>$conf-&gt;add( %matchspec, %other )</dt> 
 
<dt>$conf-&gt;add( \%entry )</dt> 
<dd>Adds a new entry to the configuration. You can either pass separate key/value pairs or a hash reference.</dd> 
<dt>$conf-&gt;remove( %spec )</dt> 
<dd>Removes (and returns) the entries that have matches for all the key/value pairs in %spec. If %spec is empty this will match all entries; so it will empty the configuration object.</dd> 
<dt>$conf-&gt;matching( $uri, $request, $response )</dt> 
 
<dt>$conf-&gt;matching( $uri )</dt> 
 
<dt>$conf-&gt;matching( $request )</dt> 
 
<dt>$conf-&gt;matching( $response )</dt> 
<dd>Returns the entries that match the given $uri, $request and $response triplet. <p>If called with a single $request object then the $uri is obtained by calling its 'uri_canonical' method. If called with a single $response object, then the request object is obtained by calling its 'request' method; and then the $uri is obtained as if a single $request was provided.</p> <p>The entries are returned with the most specific matches first. In scalar context returns the most specific match or &quot;undef&quot; in none match.</p> </dd> 
<dt>$conf-&gt;add_item( $item, %matchspec )</dt> 
 
<dt>$conf-&gt;remove_items( %spec )</dt> 
 
<dt>$conf-&gt;matching_items( $uri, $request, $response )</dt> 
<dd>Wrappers that hides the entries themselves.</dd>
</dl> <h3>Matching</h3>
<p>The following keys on a configuration entry specify matching. For all of these you can provide an array of values instead of a single value. The entry matches if at least one of the values in the array matches.</p>
<p>Entries that require match against a response object attribute will never match unless a response object was provided.</p>
<dl> 
<dt>m_scheme =&gt; $scheme</dt> 
<dd>Matches if the URI uses the specified scheme; e.g. &quot;http&quot;.</dd> 
<dt>m_secure =&gt; $bool</dt> 
<dd>If $bool is TRUE; matches if the URI uses a secure scheme. If $bool is FALSE; matches if the URI does not use a secure scheme. An example of a secure scheme is &quot;https&quot;.</dd> 
<dt>m_host_port =&gt; &quot;$hostname:$port&quot;</dt> 
<dd>Matches if the URI's host_port method return the specified value.</dd> 
<dt>m_host =&gt; $hostname</dt> 
<dd>Matches if the URI's host method returns the specified value.</dd> 
<dt>m_port =&gt; $port</dt> 
<dd>Matches if the URI's port method returns the specified value.</dd> 
<dt>m_domain =&gt; &quot;.$domain&quot;</dt> 
<dd>Matches if the URI's host method return a value that within the given domain. The hostname &quot;www.example.com&quot; will for instance match the domain &quot;.com&quot;.</dd> 
<dt>m_path =&gt; $path</dt> 
<dd>Matches if the URI's path method returns the specified value.</dd> 
<dt>m_path_prefix =&gt; $path</dt> 
<dd>Matches if the URI's path is the specified path or has the specified path as prefix.</dd> 
<dt>m_path_match =&gt; $Regexp</dt> 
<dd>Matches if the regular expression matches the URI's path. Eg. qr/\.html$/.</dd> 
<dt>m_method =&gt; $method</dt> 
<dd>Matches if the request method matches the specified value. Eg. &quot;GET&quot; or &quot;POST&quot;.</dd> 
<dt>m_code =&gt; $digit</dt> 
 
<dt>m_code =&gt; $status_code</dt> 
<dd>Matches if the response status code matches. If a single digit is specified; matches for all response status codes beginning with that digit.</dd> 
<dt>m_proxy =&gt; $url</dt> 
<dd>Matches if the request is to be sent to the given Proxy server.</dd> 
<dt>m_media_type =&gt; &quot;*/*&quot;</dt> 
 
<dt>m_media_type =&gt; &quot;text/*&quot;</dt> 
 
<dt>m_media_type =&gt; &quot;html&quot;</dt> 
 
<dt>m_media_type =&gt; &quot;xhtml&quot;</dt> 
 
<dt>m_media_type =&gt; &quot;text/html&quot;</dt> 
<dd>Matches if the response media type matches. <p>With a value of &quot;html&quot; matches if $response-&gt;content_is_html returns TRUE. With a value of &quot;xhtml&quot; matches if $response-&gt;content_is_xhtml returns TRUE.</p> </dd> 
<dt>m_uri__<i>$method</i><i></i> =&gt; undef</dt> 
<dd>Matches if the URI object provides the method.</dd> 
<dt>m_uri__<i>$method</i><i></i> =&gt; $string</dt> 
<dd>Matches if the URI's $method method returns the given value.</dd> 
<dt>m_header__<i>$field</i><i></i> =&gt; $string</dt> 
<dd>Matches if either the request or the response have a header $field with the given value.</dd> 
<dt>m_response_attr__<i>$key</i><i></i> =&gt; undef</dt> 
 
<dt>m_response_attr__<i>$key</i><i></i> =&gt; $string</dt> 
<dd>Matches if the response object has that key, or the entry has the given value.</dd>
</dl> <h2>SEE ALSO</h2>
<p>URI, HTTP::Request, HTTP::Response</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1994 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
