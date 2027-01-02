---
title: "App::Info::Handler::Carp(3)"
name: "app-info-handler-carp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-handler-carp/"
description: "App::Info::Handler::Carp – Use Carp to handle App::Info events"
---

<p>App::Info::Handler::Carp – Use Carp to handle App::Info events</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::Category::FooApp;
  use App::Info::Handler::Carp;
  my $carp = App::Info::Handler::Carp-&gt;new('carp');
  my $app = App::Info::Category::FooApp-&gt;new( on_info =&gt; $carp );
  # Or...
  my $app = App::Info::Category::FooApp-&gt;new( on_error =&gt; 'croak' );</code></pre><h2>DESCRIPTION</h2>
<p>App::Info::Handler::Carp objects handle App::Info events by passing their messages to Carp functions. This means that if you want errors to croak or info messages to carp, you can easily do that. You'll find, however, that App::Info::Handler::Carp is most effective for info and error events; unknown and prompt events are better handled by event handlers that know how to prompt users for data. See App::Info::Handler::Prompt for an example of that functionality.</p>
<p>Upon loading, App::Info::Handler::Carp registers itself with App::Info::Handler, setting up a number of strings that can be passed to an App::Info concrete subclass constructor. These strings are shortcuts that tell App::Info how to create the proper App::Info::Handler::Carp object for handling events. The registered strings are:</p>
<dl> 
<dt>carp</dt> 
<dd>Passes the event message to &quot;Carp::carp()&quot;.</dd> 
<dt>warn</dt> 
<dd>An alias for &quot;carp&quot;.</dd> 
<dt>croak</dt> 
<dd>Passes the event message to &quot;Carp::croak()&quot;.</dd> 
<dt>die</dt> 
<dd>An alias for &quot;croak&quot;.</dd> 
<dt>cluck</dt> 
<dd>Passes the event message to &quot;Carp::cluck()&quot;.</dd> 
<dt>confess</dt> 
<dd>Passes the event message to &quot;Carp::confess()&quot;.</dd>
</dl> <h2>INTERFACE</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $carp_handler = App::Info::Handler::Carp-&gt;new;
  $carp_handler = App::Info::Handler::Carp-&gt;new( level =&gt; 'carp' );
  my $croak_handler = App::Info::Handler::Carp-&gt;new( level =&gt; 'croak' );
</pre>
<p>Constructs a new App::Info::Handler::Carp object and returns it. It can take a single parameterized argument, &quot;level&quot;, which can be any one of the following values:</p>
<dl> 
<dt>carp</dt> 
<dd>Constructs a App::Info::Handler::Carp object that passes the event message to &quot;Carp::carp()&quot;.</dd> 
<dt>warn</dt> 
<dd>An alias for &quot;carp&quot;.</dd> 
<dt>croak</dt> 
<dd>Constructs a App::Info::Handler::Carp object that passes the event message to &quot;Carp::croak()&quot;.</dd> 
<dt>die</dt> 
<dd>An alias for &quot;croak&quot;.</dd> 
<dt>cluck</dt> 
<dd>Constructs a App::Info::Handler::Carp object that passes the event message to &quot;Carp::cluck()&quot;.</dd> 
<dt>confess</dt> 
<dd>Constructs a App::Info::Handler::Carp object that passes the event message to &quot;Carp::confess()&quot;.</dd>
</dl>
<p>If the &quot;level&quot; parameter is not passed, &quot;new()&quot; will default to creating an App::Info::Handler::Carp object that passes App::Info event messages to &quot;Carp::carp()&quot;.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>App::Info documents the event handling interface.</p>
<p>Carp of documents the functions used by this class.</p>
<p>App::Info::Handler::Print handles events by printing their messages to a file handle.</p>
<p>App::Info::Handler::Prompt offers event handling more appropriate for unknown and confirm events.</p>
<p>App::Info::Handler describes how to implement custom App::Info event handlers.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
