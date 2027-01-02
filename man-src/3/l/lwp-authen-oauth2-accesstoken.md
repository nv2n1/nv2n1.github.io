---
title: "LWP::Authen::OAuth2::AccessToken(3)"
name: "lwp-authen-oauth2-accesstoken"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-authen-oauth2-accesstoken/"
description: "LWP::Authen::OAuth2::AccessToken – Access tokens for OAuth2."
---

<p>LWP::Authen::OAuth2::AccessToken – Access tokens for OAuth2.</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<p>This is a base class for signing API requests with OAuth2 access tokens. A subclass should override the "request" method with something that knows how to make a request, detect the need to try to refresh, and attmpts to do that. See lWP::Authen::OAuth2::AccessToken::Bearer for an example.</p><p>Subclasses of this one are not directly useful. Please see LWP::Authen::OAuth2 for the interface that you should be using.</p><h2>METHODS</h2> <h3>&quot;from_ref&quot;</h3>
<p>Construct an access token from a hash reference. The default implementation merely blesses it as an object, defaulting the &quot;create_time&quot; field to the current time.</p>

<pre>    my $access_token = $class-&gt;from_ref($data);
</pre>
<p>If you roll your own, be aware that the fields &quot;refresh_token&quot; and &quot;_class&quot; get used for purposes out of this class' control. Any other fields may be used. Please die fatally if you cannot construct an object.</p> <h3>&quot;to_ref&quot;</h3>
<p>Construct an unblessed data structure to represent the object that can be serialized as JSON. The default implementation just creates a shallow copy and assumes there are no blessed subobjects.</p> <h3>&quot;expires_time&quot;</h3>
<p>Estimate expiration time. Not always correct, due to transit delays, clock skew, etc.</p> <h3>&quot;expires_in&quot;</h3>
<p>Estimate the seconds until expiration. Not always correct, due to transit delays, clock skew, etc.</p> <h3>&quot;should_refresh&quot;</h3>
<p>Boolean saying whether a refresh should be emitted now.</p> <h3>&quot;for_refresh&quot;</h3>
<p>Returns key/value pairs for $oauth2 (and eventually the service provider class) to use in trying to refresh.</p> <h3>&quot;copy_refresh_from&quot;</h3>
<p>Pass in a previous access token, copy anything needed to refresh.</p> <h3>&quot;request&quot;</h3>
<p>Make a request. If expiration is detected, refreshing by the best available method (if any).</p>

<pre>    my $response = $access_token-&gt;request($oauth2, @request_for_lwp);
</pre> <h3>&quot;_request&quot;</h3>
<p>Make a request with no retry logic, and return a response, and a flag for whether it is possible the access token is expired..</p>

<pre>    my ($response, $try_refresh)
        = $access_token-&gt;_request($oauth2, @request_for_lwp);
</pre>
<p><b>THIS IS THE ONLY METHOD A SUBCLASS MUST OVERRIDE!</b></p> <h2>AUTHORS</h2>
<ul> <li>Ben Tilly, &lt;btilly at gmail.com&gt;</li> <li>Thomas Klausner &lt;domm@plix.at&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2022 by Ben Tilly, Rent.com, Thomas Klausner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
