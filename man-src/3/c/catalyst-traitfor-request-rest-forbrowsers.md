---
title: "Catalyst::TraitFor::Request::REST::ForBrowsers(3)"
name: "catalyst-traitfor-request-rest-forbrowsers"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-traitfor-request-rest-forbrowsers/"
description: "Catalyst::TraitFor::Request::REST::ForBrowsers – A request trait for REST and browsers"
---

<p>Catalyst::TraitFor::Request::REST::ForBrowsers – A request trait for REST and browsers</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    use Moose;
    use namespace::autoclean;
    use Catalyst;
    use CatalystX::RoleApplicator;
    extends 'Catalyst';
    __PACKAGE__-&gt;apply_request_class_roles(qw[
        Catalyst::TraitFor::Request::REST::ForBrowsers
    ]);</code></pre><h2>DESCRIPTION</h2>
<p>Writing REST-y apps is a good thing, but if you're also trying to support web browsers, you're probably going to need some hackish workarounds. This module provides those workarounds for you.</p>
<p>Specifically, it lets you do two things. First, it lets you &quot;tunnel&quot; PUT and DELETE requests across a POST, since most browsers do not support PUT or DELETE actions (as of early 2009, at least).</p>
<p>Second, it provides a heuristic to check if the client is a web browser, regardless of what content types it claims to accept. The reason for this is that while a browser might claim to accept the &quot;application/xml&quot; content type, it's really not going to do anything useful with it, and you're best off giving it HTML.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$request-&gt;method</h3>
<p>This method works just like &quot;Catalyst::Request-&gt;method()&quot; except it allows for tunneling of PUT and DELETE requests via a POST.</p>
<p>Specifically, you can provide a form element named &quot;x-tunneled-method&quot; which can override the request method for a POST. This <i>only</i> works for a POST, not a GET.</p>
<p>You can also use a header named &quot;x-http-method-override&quot; instead (Google uses this header for its APIs).</p> <h3>$request-&gt;looks_like_browser</h3>
<p>This attribute provides a heuristic to determine whether or not the request <i>appears</i> to come from a browser. You can use this however you want. I usually use it to determine whether or not to give the client a full HTML page or some sort of serialized data.</p>
<p>This is a heuristic, and like any heuristic, it is probably wrong sometimes. Here is how it works:</p>
<ul> <li>If the request includes a header &quot;X-Request-With&quot; set to either &quot;HTTP.Request&quot; or &quot;XMLHttpRequest&quot;, this returns false. The assumption is that if you're doing XHR, you don't want the request treated as if it comes from a browser.</li> <li>If the client makes a GET request with a query string parameter &quot;content-type&quot;, and that type is <i>not</i> an HTML type, it is <i>not</i> a browser.</li> <li>If the client provides an Accept header which includes &quot;*/*&quot; as an accepted content type, the client is a browser. Specifically, it is IE7, which submits an Accept header of &quot;*/*&quot;. IE7's Accept header does not include any html types like &quot;text/html&quot;.</li> <li>If the client provides an Accept header and accepts either &quot;text/html&quot; or &quot;application/xhtml+xml&quot; it is a browser.</li> <li>If it provides an Accept header of any sort that doesn't match one of the above criteria, it is <i>not</i> a browser.</li> <li>The default is that the client is a browser.</li>
</ul>
<p>This all works well for my apps, but read it carefully to make sure it meets your expectations before using it.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &quot;&lt;autarch@urth.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-catalyst-action-rest@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. We will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 Dave Rolsky, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
