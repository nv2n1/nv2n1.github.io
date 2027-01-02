---
title: "OAuth::Lite2::Server::Endpoint::Token(3)"
name: "oauth-lite2-server-endpoint-token"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-server-endpoint-token/"
description: "OAuth::Lite2::Server::Endpoint::Token – token endpoint PSGI application"
---

<p>OAuth::Lite2::Server::Endpoint::Token – token endpoint PSGI application</p> <h2>SYNOPSIS</h2>
<p>token_endpoint.psgi</p><pre><code>    use strict;
    use warnings;
    use Plack::Builder;
    use OAuth::Lite2::Server::Endpoint::Token;
    use MyDataHandlerClass;
    builder {
        my $app = OAuth::Lite2::Server::Endpoint::Token-&gt;new(
            data_handler =&gt; 'MyDataHandlerClass',
        );
        $app-&gt;support_grant_types(qw(authorization_code refresh_token));
        $app;
    };</code></pre><h2>DESCRIPTION</h2>
<p>The instance of this class behaves as a PSGI application (subroutine reference). This is for the OAuth 2.0 token-endpoint.</p>
<p>The first thing you need to do is make your custom class, which inherits OAuth::Lite2::Server::DataHandler, and then setup the PSGI file referencing it.</p> <h2>METHODS</h2> <h3>new( %params )</h3>
<dl> 
<dt>data_handler</dt> 
<dd>The name of your custom class that inherits the OAuth::Lite2::Server::DataHandler package.</dd> 
<dt>error_uri</dt> 
<dd>Optional. This URI indicates the page that should be presented on an error. This will be included in error responses.</dd>
</dl> <h3>support_grant_type( $type )</h3>
<p>Indicates support for a specific grant type. This does not remove previously supported grant types. The available values are:</p>
<dl> 
<dt>authorization_code</dt> 
 
<dt>password</dt> 
 
<dt>client_credentials</dt> 
 
<dt>refresh_token</dt> 

</dl> <h3>support_grant_types( @types )</h3>
<p>Allows specification of multiple grant types at once. This is equivalent to calling support_grant_type once for each type in the list. The available values are:</p>
<dl> 
<dt>authorization_code</dt> 
 
<dt>password</dt> 
 
<dt>client_credentials</dt> 
 
<dt>refresh_token</dt> 

</dl> <h3>data_handler</h3>
<p>This returns the class that inherits the OAuth::Lite2::Server::DataHandler package. This is defined by the data_handler parameter of the constructor.</p> <h3>psgi_app</h3>
<p>This returns a PSGI application.</p> <h3>compile_psgi_app</h3>
<p>This will compile the PSGI application.</p> <h3>handle_request( $req )</h3>
<p>This will parse the access token request and call the data handler's method.</p> <h2>TEST</h2>
<p>You can test with OAuth::Lite2::Agent::PSGIMock and some of the client classes.</p>

<pre>    my $app = OAuth::Lite2::Server::Endpoint::Token-&gt;new(
        data_handler =&gt; 'MyDataHandlerClass',
    );
    $app-&gt;support_grant_types(qw(authorization_code refresh_token));
    my $mock_agent = OAuth::Lite2::Agent::PSGIMock-&gt;new(app =&gt; $app);
    my $client = OAuth::Lite2::Client::UsernameAndPassword-&gt;new(
        id     =&gt; q{my_client_id},
        secret =&gt; q{my_client_secret},
        agent  =&gt; $mock_agent,
    );
    my $token = $client-&gt;get_access_token(
        username =&gt; q{foo},
        password =&gt; q{bar},
    );
    ok($token);
    is($token-&gt;access_token, q{access_token_value});
</pre> <h2>AUTHOR</h2>
<p>Ryo Ito, &lt;ritou.06@gmail.com&gt;</p>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
