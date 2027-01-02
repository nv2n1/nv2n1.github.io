---
title: "Plack::Session::State::Cookie(3)"
name: "plack-session-state-cookie"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-session-state-cookie/"
description: "Plack::Session::State::Cookie – Basic cookie-based session state"
---

<p>Plack::Session::State::Cookie – Basic cookie-based session state</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  use Plack::Middleware::Session;
  my $app = sub {
      return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ 'Hello Foo' ] ];
  };
  builder {
      enable 'Session'; # Cookie is the default state
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Plack::Session::State and implements its full interface. This is the default state used in Plack::Middleware::Session.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new ( </b><b>%params</b><b> )</b></dt> 
<dd>The %params can include <i>path</i>, <i>domain</i>, <i>expires</i>, <i>secure</i>, and <i>httponly</i> options, as well as all the options accepted by Plack::Session::State.</dd> 
<dt><b>path</b></dt> 
<dd>Path of the cookie, this defaults to &quot;/&quot;;</dd> 
<dt><b>domain</b></dt> 
<dd>Domain of the cookie, if nothing is supplied then it will not be included in the cookie.</dd> 
<dt><b>expires</b></dt> 
<dd>Expiration time of the cookie in seconds, if nothing is supplied then it will not be included in the cookie, which means the session expires per browser session.</dd> 
<dt><b>secure</b></dt> 
<dd>Secure flag for the cookie, if nothing is supplied then it will not be included in the cookie.</dd> 
<dt><b>httponly</b></dt> 
<dd>HttpOnly flag for the cookie, if nothing is supplied then it will not be included in the cookie.</dd> 
<dt><b>samesite</b></dt> 
<dd>SameSite flag for the cookie, if nothing is supplied then it will not be included in the cookie.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009, 2010 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
