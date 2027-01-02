---
title: "OAuth::Lite2::Client::WebServer(3)"
name: "oauth-lite2-client-webserver"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-client-webserver/"
description: "OAuth::Lite2::Client::WebServer – OAuth 2.0 Web Server Profile Client"
---

<p>OAuth::Lite2::Client::WebServer – OAuth 2.0 Web Server Profile Client</p> <h2>SYNOPSIS</h2>
<pre><code>    my $client = OAuth::Lite2::Client::WebServer-&gt;new(
        id               =&gt; q{my_client_id},
        secret           =&gt; q{my_client_secret},
        authorize_uri    =&gt; q{http://example.org/authorize},
        access_token_uri =&gt; q{http://example.org/token},
    );
    # redirect user to authorize page.
    sub start_authorize {
        my $your_app = shift;
        my $redirect_url = $client-&gt;uri_to_redirect(
            redirect_uri =&gt; q{http://yourapp/callback},
            scope        =&gt; q{photo},
            state        =&gt; q{optional_state},
        );
        $your_app-&gt;res-&gt;redirect( $redirect_url );
    }
    # this method corresponds to the url 'http://yourapp/callback'
    sub callback {
        my $your_app = shift;
        my $code = $your_app-&gt;request-&gt;param("code");
        my $access_token = $client-&gt;get_access_token(
            code         =&gt; $code,
            redirect_uri =&gt; q{http://yourapp/callback},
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
            $your_app-&gt;start_authorize();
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
<p>Client library for OAuth 2.0 Web Server Profile.</p> <h2>METHODS</h2> <h3>new( %params )</h3>
<dl> 
<dt>id</dt> 
<dd>Client ID</dd> 
<dt>secret</dt> 
<dd>Client secret</dd> 
<dt>authorize_uri</dt> 
<dd>authorization page uri on auth-server.</dd> 
<dt>access_token_uri</dt> 
<dd>token endpoint uri on auth-server.</dd> 
<dt>refresh_token_uri</dt> 
<dd>refresh-token endpoint uri on auth-server. if you omit this, access_token_uri is used instead.</dd> 
<dt>agent</dt> 
<dd>user agent. if you omit this, LWP::UserAgent's object is set by default. You can use your custom agent or preset-agents. <p>See also</p> <p>OAuth::Lite2::Agent::Dump OAuth::Lite2::Agent::Strict OAuth::Lite2::Agent::PSGIMock</p> </dd>
</dl> <h3>uri_to_redirect( %params )</h3> <h3>get_access_token( %params )</h3>
<p>execute verification, and returns OAuth::Lite2::Client::Token object.</p>
<dl> 
<dt>code</dt> 
<dd>Authorization-code that is issued beforehand by server</dd> 
<dt>redirect_uri</dt> 
<dd>The URL that has used for user authorization's callback</dd>
</dl> <h3>refresh_access_token( %params )</h3>
<p>Refresh access token by refresh_token, returns OAuth::Lite2::Client::Token object.</p>
<dl> 
<dt>refresh_token</dt> 

</dl> <h3>get_server_state</h3>
<p>Obtain OAuth::Lite2::Client::ServerState object.</p> <h3>last_request</h3>
<p>Returns a HTTP::Request object that is used when you obtain or refresh access token last time internally.</p> <h3>last_request</h3>
<p>Returns a HTTP::Response object that is used when you obtain or refresh access token last time internally.</p> <h2>AUTHOR</h2>
<p>Ryo Ito, &lt;ritou.06@gmail.com&gt;</p>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
