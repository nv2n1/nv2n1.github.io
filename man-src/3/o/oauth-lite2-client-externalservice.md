---
title: "OAuth::Lite2::Client::ExternalService(3)"
name: "oauth-lite2-client-externalservice"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-client-externalservice/"
description: "OAuth::Lite2::Client::ExternalService – OAuth 2.0 Federated Assertion Profile Client"
---

<p>OAuth::Lite2::Client::ExternalService – OAuth 2.0 Federated Assertion Profile Client</p> <h2>SYNOPSIS</h2>
<pre><code>    my $client = OAuth::Lite2::Client::ExternalService-&gt;new(
        id               =&gt; q{my_client_id},
        secret           =&gt; q{my_client_secret},
        access_token_uri =&gt; q{http://example.org/token},
    );
    sub get_access_token {
        my $your_app = shift;
        my $access_token = $client-&gt;get_access_token(
            assertion =&gt; $your_app-&gt;request-&gt;param("assertion"), 
            scope     =&gt; q{photo}, 
        ) or return $your_app-&gt;error( $client-&gt;errstr );
        $your_app-&gt;store-&gt;save( access_token  =&gt; $access_token-&gt;access_token  );
        $your_app-&gt;store-&gt;save( expires_at    =&gt; time() + $access_token-&gt;expires_in    );
        $your_app-&gt;store-&gt;save( refresh_token =&gt; $access_token-&gt;refresh_token );
    }
    sub refresh_access_token {
        my $your_app = shift;
        my $access_token = $client-&gt;refresh_access_token(
            refresh_token =&gt; $refresh_token,
        ) or return $your_app-&gt;error( $client-&gt;errstr );
        $your_app-&gt;store-&gt;save( access_token  =&gt; $access_token-&gt;access_token  );
        $your_app-&gt;store-&gt;save( expires_at    =&gt; time() + $access_token-&gt;expires_in    );
        $your_app-&gt;store-&gt;save( refresh_token =&gt; $access_token-&gt;refresh_token );
    }
    sub access_to_protected_resource {
        my $your_app = shift;
        my $access_token  = $your_app-&gt;store-&gt;get("access_token");
        my $expires_at    = $your_app-&gt;store-&gt;get("expires_at");
        my $refresh_token = $your_app-&gt;store-&gt;get("refresh_token");
        unless ($access_token) {
            $your_app-&gt;show_reauthorize_page();
            return;
        }
        if ($expires_at &lt; time()) {
            $your_app-&gt;refresh_access_token();
            return;
        }
        my $req = HTTP::Request-&gt;new( GET =&gt; q{http://example.org/photo} );
        $req-&gt;header( Authorization =&gt; sprintf(q{OAuth %s}, $access_token) );
        my $agent = LWP::UserAgent-&gt;new;
        my $res = $agent-&gt;request($req);
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>OAuth 2.0 Federated Assertion Profile Client.</p> <h3>new( %params )</h3>
<dl> 
<dt>id</dt> 
<dd>Client ID</dd> 
<dt>secret</dt> 
<dd>Client secret</dd> 
<dt>access_token_uri</dt> 
<dd>token endpoint uri on auth-server.</dd> 
<dt>refresh_token_uri</dt> 
<dd>refresh-token endpoint uri on auth-server. if you omit this, access_token_uri is used instead.</dd> 
<dt>agent</dt> 
<dd>user agent. if you omit this, LWP::UserAgent's object is set by default. You can use your custom agent or preset-agents. <p>See also</p> <p>OAuth::Lite2::Agent::Dump OAuth::Lite2::Agent::Strict OAuth::Lite2::Agent::PSGIMock</p> </dd>
</dl> <h3>get_access_token( %params )</h3>
<dl> 
<dt>assertion</dt> 
 
<dt>type</dt> 
 
<dt>iss</dt> 
 
<dt>aud</dt> 
 
<dt>scope</dt> 

</dl> <h3>refresh_access_token( %params )</h3>
<dl> 
<dt>refresh_token</dt> 

</dl> <h3>last_request</h3>
<p>Returns a HTTP::Request object that is used when you obtain or refresh access token last time internally.</p> <h3>last_response</h3>
<p>Returns a HTTP::Response object that is used when you obtain or refresh access token last time internally.</p> <h2>AUTHOR</h2>
<p>Ryo Ito, &lt;ritou.06@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014 by Ryo Ito</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
