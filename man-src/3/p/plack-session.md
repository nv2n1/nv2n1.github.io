---
title: "Plack::Session(3)"
name: "plack-session"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-session/"
description: "Plack::Session – Middleware for session management"
---

<p>Plack::Session – Middleware for session management</p> <h2>SYNOPSIS</h2>
<pre><code>  # Use with Middleware::Session
  enable "Session";
  # later in your app
  use Plack::Session;
  my $app = sub {
      my $env = shift;
      my $session = Plack::Session-&gt;new($env);
      $session-&gt;id;
      $session-&gt;get($key);
      $session-&gt;set($key, $value);
      $session-&gt;remove($key);
      $session-&gt;keys;
      $session-&gt;expire;
  };</code></pre><h2>DESCRIPTION</h2>
<p>This is the core session object, you probably want to look at Plack::Middleware::Session, unless you are writing your own session middleware component.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new ( </b><b>$env</b><b> )</b></dt> 
<dd>The constructor takes a PSGI request env hash reference.</dd> 
<dt><b>id</b></dt> 
<dd>This is the accessor for the session id.</dd>
</dl> <h3>Session Data Management</h3>
<p>These methods allows you to read and write the session data like Perl's normal hash.</p>
<dl> 
<dt><b>get ( </b><b>$key</b><b> )</b></dt> 
 
<dt><b>set ( </b><b>$key</b><b>, </b><b>$value</b><b> )</b></dt> 
 
<dt><b>remove ( </b><b>$key</b><b> )</b></dt> 
 
<dt><b>keys</b></dt> 
 
<dt><b>session</b>, <b>dump</b></dt> 

</dl> <h3>Session Lifecycle Management</h3>
<dl> 
<dt><b>expire</b></dt> 
<dd>This method can be called to expire the current session id.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009, 2010 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
