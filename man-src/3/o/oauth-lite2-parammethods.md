---
title: "OAuth::Lite2::ParamMethods(3)"
name: "oauth-lite2-parammethods"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-parammethods/"
description: "OAuth::Lite2::ParamMethods – store of builders/parsers for OAuth 2.0 parameters"
---

<p>OAuth::Lite2::ParamMethods – store of builders/parsers for OAuth 2.0 parameters</p> <h2>SYNOPSIS</h2>
<pre><code>    use OAuth::Lite2::ParamMethods qw(AUTH_HEADER FORM_BODY URI_QUERY);
    # client side
    my $builder = OAuth::Lite2::ParamMethods-&gt;get_request_builder( AUTH_HEADER );
    my $req = $builder-&gt;build_request(...);
    # server side
    my $parser = OAuth::Lite2::ParamMethods-&gt;get_param_parser( $plack_request )
        or $app-&gt;error("This is not OAuth 2.0 request");
    my ($token, $params) = $parser-&gt;parse( $plack_request );</code></pre><h2>DESCRIPTION</h2>
<p>Store of builders/parsers for OAuth 2.0 parameters</p> <h2>CONSTANTS</h2>
<dl> 
<dt>AUTH_HEADER</dt> 
 
<dt>FORM_BODY</dt> 
 
<dt>URI_QUERY</dt> 

</dl> <h2>METHODS</h2> <h3>get_param_parser( $plack_request )</h3>
<p>Pass a Plack::Request object and proper parser for the request.</p>

<pre>    my $parser = OAuth::Lite2::ParamMethods-&gt;get_param_parser( $plack_request )
        or $app-&gt;error(&quot;This is not OAuth 2.0 request&quot;);
    my ($token, $params) = $parser-&gt;parse( $plack_request );
</pre> <h3>get_request_builder( $type )</h3>
<p>Returns proper HTTP request builder for the passed $type.</p>

<pre>    my $builder = OAuth::Lite2::ParamMethods-&gt;get_request_builder( AUTH_HEADER );
    my $req = $builder-&gt;build_request(...);
</pre> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::ParamMethod::AuthHeader OAuth::Lite2::ParamMethod::FormEncodedBody OAuth::Lite2::ParamMethod::URIQueryParameter</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
