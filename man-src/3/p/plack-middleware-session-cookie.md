---
title: "Plack::Middleware::Session::Cookie(3)"
name: "plack-middleware-session-cookie"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-session-cookie/"
description: "Plack::Middleware::Session::Cookie – Session middleware that saves session data in the cookie"
---

<p>Plack::Middleware::Session::Cookie – Session middleware that saves session data in the cookie</p> <h2>SYNOPSIS</h2>
<pre><code>  enable 'Session::Cookie',
    session_key =&gt; 'my_session',
    expires     =&gt; 3600, # 1 hour
    secret      =&gt; 'top-secret'
    ;</code></pre><h2>DESCRIPTION</h2>
<p>This middleware component allows you to use the cookie as a sole cookie state and store, without any server side storage to do the session management. This middleware utilizes its own state and store automatically for you, so you can't override the objects.</p> <h2>CONFIGURATIONS</h2>
<p>This middleware is a subclass of Plack::Middleware::Session and accepts most configuration of the parent class. In addition, following options are accepted.</p>
<dl> 
<dt>secret</dt> 
<dd>Server side secret to sign the session data using HMAC SHA1. Defaults to nothing (i.e. do not sign) but <b>strongly recommended</b> to set your own secret string. <p>Unless you use your own serializer/deserializer, running this middleware without setting a secret is vulnerable to arbitrary code execution. <b>In the future release it will be required to set the</b> <b>secret</b>.</p> </dd> 
<dt>session_key, domain, expires, path, secure, httponly, samesite</dt> 
<dd>Accessors for the cookie attributes. See Plack::Session::State::Cookie for these options.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Rack::Session::Cookie &lt;http://www.rubydoc.info/github/rack/rack/Rack/Session/Cookie&gt; Dancer::Session::Cookie</p>
