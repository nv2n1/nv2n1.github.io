---
title: "Plack::Middleware::Auth::Basic(3)"
name: "plack-middleware-auth-basic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-auth-basic/"
description: "Plack::Middleware::Auth::Basic – Simple basic authentication middleware"
---

<p>Plack::Middleware::Auth::Basic – Simple basic authentication middleware</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  my $app = sub { ... };
  builder {
      enable "Auth::Basic", authenticator =&gt; \&amp;authen_cb;
      $app;
  };
  sub authen_cb {
      my($username, $password, $env) = @_;
      return $username eq 'admin' &amp;&amp; $password eq 's3cr3t';
  }</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::Auth::Basic is a basic authentication handler for Plack.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>authenticator</dt> 
<dd>A callback function that takes username, password and PSGI environment supplied and returns whether the authentication succeeds. Required. <p>Authenticator can also be an object that responds to &quot;authenticate&quot; method that takes username and password and returns boolean, so any backends for Authen::Simple are perfect to use:</p>  <pre>  use Authen::Simple::LDAP;
  enable &quot;Auth::Basic&quot;, authenticator =&gt; Authen::Simple::LDAP-&gt;new(...);
    </pre> <p>For authentication based on &quot;htpasswd&quot; files:</p>  <pre>  use Authen::Simple::Passwd;
  enable &quot;Auth::Basic&quot;,
    realm =&gt; &quot;Password protected area&quot;,
    authenticator =&gt; Authen::Simple::Passwd-&gt;new(
      path =&gt; &quot;/path/to/.htpasswd&quot;,
    );
    </pre> </dd> 
<dt>realm</dt> 
<dd>Realm name to display in the basic authentication dialog. Defaults to <i>restricted area</i>.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>This middleware expects that the application has a full access to the headers sent by clients in PSGI environment. That is normally the case with standalone Perl PSGI web servers such as Starman or HTTP::Server::Simple::PSGI.</p>
<p>However, in a web server configuration where you can't achieve this (i.e. using your application via Apache's mod_cgi), this middleware does not work since your application can't know the value of &quot;Authorization:&quot; header.</p>
<p>If you use Apache as a web server and CGI to run your PSGI application, you can either a) compile Apache with &quot;-DSECURITY_HOLE_PASS_AUTHORIZATION&quot; option, or b) use mod_rewrite to pass the Authorization header to the application with the rewrite rule like following.</p>

<pre>  RewriteEngine on
  RewriteRule .* - [E=HTTP_AUTHORIZATION:%{HTTP:Authorization},L]
</pre> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack</p>
