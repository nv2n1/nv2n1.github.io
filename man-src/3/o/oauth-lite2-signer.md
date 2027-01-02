---
title: "OAuth::Lite2::Signer(3)"
name: "oauth-lite2-signer"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-signer/"
description: "OAuth::Lite2::Signer – OAuth 2.0 signature (DEPRECATED)"
---

<p>OAuth::Lite2::Signer – OAuth 2.0 signature (DEPRECATED)</p> <h2>SYNOPSIS</h2>
<pre><code>    my $signed_params = OAuth::Lite2::Signer-&gt;sign(
        secret    =&gt; q{my_token_secret},
        algorithm =&gt; q{hmac-sha256},
        method    =&gt; q{GET},
        url       =&gt; q{http://example.org/protected/resource},
    );</code></pre><h2>DESCRIPTION</h2>
<p>DEPRECATED. This is for old version of OAuth 2.0 draft specification.</p>
<p>This is for client to generate signed request, or for server to verify received request.</p> <h2>METHODS</h2> <h3>sign( %params )</h3>
<p>Returns the hash reference that includes parameters for OAuth 2.0 signed request.</p>

<pre>    my $signed_params = OAuth::Lite2::Signer-&gt;sign(
        secret    =&gt; q{my_token_secret},
        algorithm =&gt; q{hmac-sha256},
        method    =&gt; q{GET},
        url       =&gt; q{http://example.org/protected/resource},
    );
</pre>
<dl> 
<dt>secret</dt> 
<dd>Access token secret.</dd> 
<dt>algorithm</dt> 
<dd>The algorithm what you make signature with.</dd> 
<dt>method</dt> 
<dd>HTTP method of the request.</dd> 
<dt>url</dt> 
<dd>URL of the request.</dd> 
<dt>debug_nonce</dt> 
<dd>Optional. If you omit this, nonce string is automatically generate random string.</dd> 
<dt>debug_timestamp</dt> 
<dd>Optional. If you omit this, current timestamp is set.</dd>
</dl> <h3>normalize_string( %params )</h3>
<p>Returns normalized string according to the specification.</p>
<dl> 
<dt>host</dt> 
<dd>host part of the url.</dd> 
<dt>port</dt> 
<dd>If you omit this, 80 is set by default.</dd> 
<dt>nonce</dt> 
<dd>Random string.</dd> 
<dt>timestamp</dt> 
<dd>unix timestamp.</dd> 
<dt>algorithm</dt> 
<dd>name of hmac hash algorithm.</dd> 
<dt>method</dt> 
<dd>HTTP method of the request.</dd> 
<dt>url</dt> 
<dd>URL of the request.</dd>
</dl> <h3>verify( %params )</h3>
<p>Verify a signed request.</p>

<pre>    unless ( OAuth::Lite2::Signer-&gt;verify( %params ) ) {
        $app-&gt;error(&quot;Invalid request&quot;);
    }
</pre>
<dl> 
<dt>signature</dt> 
<dd>'signature' parameter of the received request.</dd> 
<dt>secret</dt> 
<dd>The access token secret.</dd> 
<dt>algorithm</dt> 
<dd>'algorithm' parameter of the received request.</dd> 
<dt>method</dt> 
<dd>HTTP method of the received request.</dd> 
<dt>url</dt> 
<dd>URL of the received request.</dd> 
<dt>nonce</dt> 
<dd>'nonce' parameter of the received request.</dd> 
<dt>timestamp</dt> 
<dd>'timestamp' parameter of the received request.</dd>
</dl> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
