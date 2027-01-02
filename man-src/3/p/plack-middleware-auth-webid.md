---
title: "Plack::Middleware::Auth::WebID(3)"
name: "plack-middleware-auth-webid"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-auth-webid/"
description: "Plack::Middleware::Auth::WebID – authentication middleware for WebID"
---

<p>Plack::Middleware::Auth::WebID – authentication middleware for WebID</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  
  my $app   = sub { ... };
  my $cache = CHI-&gt;new( ... );
  
  sub unauthenticated
  {
    my ($self, $env) = @_;
    return [
      403,
      [ 'Content-Type' =&gt; 'text/plain' ],
      [ '403 Forbidden' ],
    ];
  }
  
  builder
  {
    enable "Auth::WebID",
        cache     =&gt; $cache,
        on_unauth =&gt; \&amp;unauthenticated;
    $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::Auth::WebID is a WebID handler for Plack.</p>
<p>If authentication is successful, then the handler sets &quot;$env-&gt;{WEBID}&quot; to the user's WebID URI, and sets &quot;$env-&gt;{WEBID_OBJECT}&quot; to a Web::ID object.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>cache</dt> 
<dd>This may be set to an object that will act as a cache for Web::ID objects. <p>Plack::Middleware::Auth::WebID does not care what package you use for your caching needs. CHI, Cache::Cache and Cache should all work. In fact, any package that provides a similar one-argument &quot;get&quot; and a two-argument &quot;set&quot; ought to work. Which should you use? Well CHI seems to be best, however it's Moose-based, so usually too slow for CGI applications. Use Cache::Cache for CGI, and CHI otherwise.</p> <p>You don't need to set a cache at all, but if there's no cache, then reauthentication (which is computationally expensive) happens for every request. Use of a cache with an expiration time of around 15 minutes should significantly speed up the responsiveness of a WebID-secured site. (For forking servers you probably want a cache that is shared between processes, such as a memcached cache.)</p> </dd> 
<dt>on_unauth</dt> 
<dd>Coderef that will be called if authentication is not successful. You can use this to return a &quot;403 Forbidden&quot; page for example, or try an alternative authentication method. <p>The default coderef used will simply run the application as normal, but setting &quot;$env-&gt;{WEBID}&quot; to the empty string.</p> </dd> 
<dt>webid_class</dt> 
<dd>Name of an alternative class to use for WebID authentication instead of Web::ID. Note that any such class would need to provide a compatible &quot;new&quot; constructor.</dd> 
<dt>certificate_env_key</dt> 
<dd>The key within $env where Plack::Middleware::Auth::WebID can find a PEM-encoded client SSL certificate. <p>Apache keeps this information in &quot;$env-&gt;{'SSL_CLIENT_CERT'}&quot;, so it should be no surprise that this setting defaults to 'SSL_CLIENT_CERT'.</p> </dd> 
<dt>no_object_please</dt> 
<dd>Suppresses setting &quot;$env-&gt;{WEBID_OBJECT}&quot;. &quot;$env-&gt;{WEBID}&quot; will still be set as usual.</dd>
</dl> <h2>SERVER SUPPORT</h2>
<p>WebID is an authentication system based on the Semantic Web and HTTPS. It relies on client certificates (but not on certification authorities; self-signed certificates are OK).</p>
<p>So for this authentication module to work...</p>
<ul> <li>You need to be using a server which supports HTTPS. <p>Many web PSGI web servers (e.g. HTTP::Server::Simple, Starman, etc) do not support HTTPS natively. In some cases these are used with an HTTPS proxy in front of them.</p> </li> <li>Your HTTPS server needs to request a client certificate from the client.</li> <li>Your HTTPS server needs to expose the client certificate to Plack via $env. <p>If you're using an HTTPS proxy in front of a non-HTTPS web server, then you might need to be creative to find a way to forward this information to your backend web server.</p> </li> <li>The client browser needs to have a WebID-compatible certificate installed. <p>Nuff said.</p> </li>
</ul> <h3>Apache2 (mod_perl and CGI)</h3>
<p>The <b>SSLVerifyClient</b> directive can be used to tell Apache that you want it to request a certificate from the client.</p>
<p>Apache is able to deposit the certifcate in an environment variable called SSL_CLIENT_CERT. However by default it might not. Check out the <b>SSLOptions</b> directive and enable the &quot;ExportCertData&quot; option, or if you're using mod_perl try Plack::Middleware::Apache2::ModSSL.</p> <h3>Gepok</h3>
<p>Gepok is one of a very small number of PSGI-compatible web servers that supports HTTPS natively. As of 0.20 it will request client certificates, but you will need to use Plack::Middleware::GepokX::ModSSL in order to make the certificate available in the PSGI $env hashref.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Web-ID&gt;.</p> <h2>SEE ALSO</h2>
<p>Plack, Web::ID, Web::ID::FAQ.</p>
<p>General WebID information: &lt;http://webid.info/&gt;, &lt;http://www.w3.org/wiki/WebID&gt;, &lt;http://www.w3.org/2005/Incubator/webid/spec/&gt;, &lt;http://lists.foaf-project.org/mailman/listinfo/foaf-protocols&gt;.</p>
<p>Apache mod_ssl: Plack::Middleware::Apache2::ModSSL, Apache2::ModSSL, &lt;http://httpd.apache.org/docs/2.0/mod/mod_ssl.html&gt;.</p>
<p>Gepok: Gepok, Plack::Middleware::GepokX::ModSSL.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
