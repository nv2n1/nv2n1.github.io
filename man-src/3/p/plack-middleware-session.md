---
title: "Plack::Middleware::Session(3)"
name: "plack-middleware-session"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-session/"
description: "Plack::Middleware::Session – Middleware for session management"
---

<p>Plack::Middleware::Session – Middleware for session management</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  my $app = sub {
      my $env = shift;
      my $session = $env-&gt;{'psgix.session'};
      return [
          200,
          [ 'Content-Type' =&gt; 'text/plain' ],
          [ "Hello, you've been here for ", $session-&gt;{counter}++, "th time!" ],
      ];
  };
  builder {
      enable 'Session';
      $app;
  };
  # Or, use the File store backend (great if you use multiprocess server)
  # For more options, see perldoc Plack::Session::Store::File
  builder {
      enable 'Session', store =&gt; 'File';
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>This is a Plack Middleware component for session management. By default it will use cookies to keep session state and store data in memory. This distribution also comes with other state and store solutions. See perldoc for these backends how to use them.</p>
<p>It should be noted that we store the current session as a hash reference in the &quot;psgix.session&quot; key inside the $env where you can access it as needed.</p>
<p><b>NOTE:</b> As of version 0.04 the session is stored in &quot;psgix.session&quot; instead of &quot;plack.session&quot;.</p> <h3>State</h3>
<dl> 
<dt>Plack::Session::State</dt> 
<dd>This will maintain session state by passing the session through the request params. It does not do this automatically though, you are responsible for passing the session param.</dd> 
<dt>Plack::Session::State::Cookie</dt> 
<dd>This will maintain session state using browser cookies.</dd>
</dl> <h3>Store</h3>
<dl> 
<dt>Plack::Session::Store</dt> 
<dd>This is your basic in-memory session data store. It is volatile storage and not recommended for multiprocessing environments. However it is very useful for development and testing.</dd> 
<dt>Plack::Session::Store::File</dt> 
<dd>This will persist session data in a file. By default it uses Storable but it can be configured to have a custom serializer and deserializer.</dd> 
<dt>Plack::Session::Store::Cache</dt> 
<dd>This will persist session data using the Cache interface.</dd> 
<dt>Plack::Session::Store::Null</dt> 
<dd>Sometimes you don't care about storing session data, in that case you can use this noop module.</dd>
</dl> <h2>OPTIONS</h2>
<p>The following are options that can be passed to this module.</p>
<dl> 
<dt><i>state</i></dt> 
<dd>This is expected to be an instance of Plack::Session::State or an object that implements the same interface. If no option is provided the default Plack::Session::State::Cookie will be used.</dd> 
<dt><i>store</i></dt> 
<dd>This is expected to be an instance of Plack::Session::Store or an object that implements the same interface. If no option is provided the default Plack::Session::Store will be used. <p>It should be noted that this default is an in-memory volatile store is only suitable for development (or single process servers). For a more robust solution see Plack::Session::Store::File or Plack::Session::Store::Cache.</p> </dd>
</dl> <h2>PLACK REQUEST OPTIONS</h2>
<p>In addition to providing a &quot;psgix.session&quot; key in $env for persistent session information, this module also provides a &quot;psgix.session.options&quot; key which can be used to control the behavior of the module per-request. The following sub-keys exist:</p>
<dl> 
<dt><i>change_id</i></dt> 
<dd>If set to a true value, forces the session identifier to change (rotate). This should always be done after logging in, to prevent session fixation attacks from subdomains; see &lt;http://en.wikipedia.org/wiki/Session_fixation#Attacks_using_cross-subdomain_cooking&gt;</dd> 
<dt><i>expire</i></dt> 
<dd>If set to a true value, expunges the session from the store, and clears the state in the client.</dd> 
<dt><i>no_store</i></dt> 
<dd>If set to a true value, no changes made to the session in this request will be saved to the store. Either &quot;expire&quot; and &quot;change_id&quot; take precedence over this, as both need to update the session store.</dd> 
<dt><i>late_store</i></dt> 
<dd>If set to a true value, the session will be saved at the <i>end</i> of the request, after all data has been sent to the client -- this may be required if streaming responses attempt to alter the session after the header has already been sent to the client. Note, however, that it introduces a possible race condition, where the server attempts to store the updated session before the client makes the next request. For redirects, or other responses on which the client needs do minimal processing before making a second request, this race is quite possible to win -- causing the second request to obtain stale session data.</dd> 
<dt><i>id</i></dt> 
<dd>This key contains the session identifier of the session. It should be considered read-only; to generate a new identifier, use &quot;change_id&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009, 2010 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
