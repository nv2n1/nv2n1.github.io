---
title: "Plack::Session::Store(3)"
name: "plack-session-store"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-session-store/"
description: "Plack::Session::Store – Basic in-memory session store"
---

<p>Plack::Session::Store – Basic in-memory session store</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  use Plack::Middleware::Session;
  use Plack::Session::Store;
  my $app = sub {
      return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ 'Hello Foo' ] ];
  };
  builder {
      enable 'Session'; # this is the default store
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>This is a very basic in-memory session data store. It is volatile storage and not recommended for multiprocessing environments. However it is very useful for development and testing.</p>
<p>This should be considered the store &quot;base&quot; class (although subclassing is not a requirement) and defines the spec for all <b>Plack::Session::Store::*</b> modules. You will only need to override a couple methods if you do subclass. See the other <b>Plack::Session::Store::*</b> for examples of this.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new ( </b><b>%params</b><b> )</b></dt> 
<dd>No parameters are expected to this constructor.</dd>
</dl> <h3>Session Data Management</h3>
<p>These methods fetch data from the session storage. It's designed to store or delete multiple keys at a time.</p>
<dl> 
<dt><b>fetch ( </b><b>$session_id</b><b> )</b></dt> 
 
<dt><b>store ( </b><b>$session_id</b><b>, </b><b>$session</b><b> )</b></dt> 

</dl> <h3>Storage Management</h3>
<dl> 
<dt><b>remove ( </b><b>$session_id</b><b> )</b></dt> 
<dd>This method is called by the Plack::Session &quot;expire&quot; method and is used to remove any session data.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009, 2010 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
