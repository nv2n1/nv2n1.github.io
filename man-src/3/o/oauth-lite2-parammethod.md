---
title: "OAuth::Lite2::ParamMethod(3)"
name: "oauth-lite2-parammethod"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-parammethod/"
description: "OAuth::Lite2::ParamMethod – base class of builder/parser for OAuth 2.0 parameters"
---

<p>OAuth::Lite2::ParamMethod – base class of builder/parser for OAuth 2.0 parameters</p> <h2>SYNOPSIS</h2>
<pre><code>    my $meth = OAuth::Lite2::ParamMethod::Foo-&gt;new;
    
    # server side
    if ($meth-&gt;match( $plack_request )) {
        my ($token, $params) = $meth-&gt;parse( $plack_request );
    }
    # client side
    my $http_req = $meth-&gt;request_builder(...);</code></pre><h2>DESCRIPTION</h2>
<p>base class of builder/parser for OAuth 2.0 parameters</p> <h2>METHODS</h2> <h3>new</h3>
<p>Constructor</p> <h3>match( $plack_request )</h3>
<p>Returns true if passed Plack::Request object is matched for the type of this method.</p>

<pre>    if ( $meth-&gt;match( $plack_request ) ) {
        ...
    }
</pre> <h3>parse( $plack_request )</h3>
<p>Parse the Plack::Request, and returns access token and oauth parameters.</p>

<pre>    my ($token, $params) = $meth-&gt;parse( $plack_request );
</pre> <h3>build_request( %params )</h3>
<p>Build HTTP::Request object.</p>

<pre>    my $req = $meth-&gt;build_request(
        url          =&gt; $url,
        method       =&gt; $http_method,
        token        =&gt; $access_token,
        oauth_params =&gt; $oauth_params,
        params       =&gt; $params,
        content      =&gt; $content,
        headers      =&gt; $headers,
    );
</pre> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::ParamMethods OAuth::Lite2::ParamMethod::AuthHeader OAuth::Lite2::ParamMethod::FormEncodedBody OAuth::Lite2::ParamMethod::URIQueryParameter</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
