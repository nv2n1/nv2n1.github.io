---
title: "Plack::Component(3)"
name: "plack-component"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-component/"
description: "Plack::Component – Base class for PSGI endpoints"
---

<p>Plack::Component – Base class for PSGI endpoints</p> <h2>SYNOPSIS</h2>
<pre><code>  package Plack::App::Foo;
  use parent qw( Plack::Component );
  sub call {
      my($self, $env) = @_;
      # Do something with $env
      my $res = ...; # create a response ...
      # return the response
      return $res;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Component is the base class shared between Plack::Middleware and &quot;Plack::App::*&quot; modules. If you are writing middleware, you should inherit from Plack::Middleware, but if you are writing a Plack::App::* you should inherit from this directly.</p> <h2>REQUIRED METHOD</h2>
<dl> 
<dt>call ($env)</dt> 
<dd>You are expected to implement a &quot;call&quot; method in your component. This is where all the work gets done. It receives the PSGI $env hash-ref as an argument and is expected to return a proper PSGI response value.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>new (%opts | \%opts)</dt> 
<dd>The constructor accepts either a hash or a hashref and uses that to create the instance. It will call no other methods and simply return the instance that is created.</dd> 
<dt>prepare_app</dt> 
<dd>This method is called by &quot;to_app&quot; and is meant as a hook to be used to prepare your component before it is packaged as a PSGI $app.</dd> 
<dt>to_app</dt> 
<dd>This is the method used in several parts of the Plack infrastructure to convert your component into a PSGI $app. You should not ever need to override this method; it is recommended to use &quot;prepare_app&quot; and &quot;call&quot; instead.</dd> 
<dt>response_cb</dt> 
<dd>This is a wrapper for &quot;response_cb&quot; in Plack::Util. See &quot;RESPONSE CALLBACK&quot; in Plack::Middleware for details.</dd>
</dl> <h2>OBJECT LIFECYCLE</h2>
<p>Objects for the derived classes (Plack::App::* or Plack::Middleware::*) are created at the PSGI application compile phase using &quot;new&quot;, &quot;prepare_app&quot; and &quot;to_app&quot;, and the created object persists during the web server lifecycle, unless it is running on the non-persistent environment like CGI. &quot;call&quot; is invoked against the same object whenever a new request comes in.</p>
<p>You can check if it is running in a persistent environment by checking &quot;psgi.run_once&quot; key in the $env being true (non-persistent) or false (persistent), but it is best for you to write your middleware safely for a persistent environment. To accomplish that, you should avoid saving per-request data like $env in your object.</p> <h2>BACKWARDS COMPATIBILITY</h2>
<p>The Plack::Middleware module used to inherit from Class::Accessor::Fast, which has been removed in favor of the Plack::Util::Accessor module. When developing new components it is recommended to use Plack::Util::Accessor like so:</p>

<pre>  use Plack::Util::Accessor qw( foo bar baz );
</pre>
<p>However, in order to keep backwards compatibility this module provides a &quot;mk_accessors&quot; method similar to Class::Accessor::Fast. New code should not use this and use Plack::Util::Accessor instead.</p> <h2>SEE ALSO</h2>
<p>Plack Plack::Builder Plack::Middleware</p>
