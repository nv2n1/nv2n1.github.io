---
title: "Tangence::Client(3)"
name: "tangence-client"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-client/"
description: "\"Tangence::Client\" – mixin class for building a \"Tangence\" client"
---

<p>&quot;Tangence::Client&quot; – mixin class for building a &quot;Tangence&quot; client</p> <h2>SYNOPSIS</h2>
<p>This class is a mixin, it cannot be directly constructed</p><pre><code>   package Example::Client;
   use base qw( Base::Client Tangence::Client );
   sub connect
   {
      my $self = shift;
      $self-&gt;SUPER::connect( @_ );
      $self-&gt;tangence_connected;
      wait_for { defined $self-&gt;rootobj };
   }
   sub tangence_write
   {
      my $self = shift;
      $self-&gt;write( $_[0] );
   }
   sub on_read
   {
      my $self = shift;
      $self-&gt;tangence_readfrom( $_[0] );
   }
   package main;
   my $client = Example::Client-&gt;new;
   $client-&gt;connect( "server.location.here" );
   my $rootobj = $client-&gt;rootobj;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides mixin to implement a &quot;Tangence&quot; client connection. It should be mixed in to an object used to represent a single connection to a server. It provides a central location in the client to store object proxies, including to the root object and the registry, and coordinates passing messages between the server and the object proxies it contains.</p>
<p>This is a subclass of Tangence::Stream which provides implementations of the required &quot;handle_request_&quot; methods. A class mixing in &quot;Tangence::Client&quot; must still provide the &quot;tangence_write&quot; method required for sending data to the server.</p>
<p>For an example of a class that uses this mixin, see Net::Async::Tangence::Client.</p> <h2>PROVIDED METHODS</h2>
<p>The following methods are provided by this mixin.</p> <h3>rootobj</h3>
<pre>   $rootobj = $client-&gt;rootobj;
</pre>
<p>Returns a Tangence::ObjectProxy to the server's root object</p> <h3>registry</h3>
<pre>   $registry = $client-&gt;registry;
</pre>
<p>Returns a Tangence::ObjectProxy to the server's object registry if one has been received, or &quot;undef&quot; if not.</p>
<p>This method is now deprecated in favour of &quot;get_registry&quot;. Additionally note that currently the client will attempt to request the registry at connection time, but a later version of this module will stop doing that, so users who need access to it should call &quot;get_registry&quot;.</p> <h3>get_registry</h3>
<pre>   $registry = await $client-&gt;get_registry;
</pre>
<p>Returns a Future that will yield a Tangence::ObjectProxy to the server's registry object.</p>
<p>Note that not all servers may permit access to the registry.</p> <h3>tangence_connected</h3>
<pre>   $client-&gt;tangence_connected( %args );
</pre>
<p>Once the base connection to the server has been established, this method should be called to perform the initial work of requesting the root object and the registry.</p>
<p>It takes the following named arguments:</p>
<dl> 
<dt>do_init =&gt; BOOL</dt> 
<dd>Ignored. Maintained for compatibility with previous version that allowed this to be disabled.</dd> 
<dt>on_root =&gt; CODE</dt> 
<dd>Optional callback to be invoked once the root object has been returned. It will be passed a Tangence::ObjectProxy to the root object.  <pre>   $on_root-&gt;( $rootobj );
    </pre> </dd> 
<dt>on_registry =&gt; CODE</dt> 
<dd>Optional callback to be invoked once the registry has been returned. It will be passed a Tangence::ObjectProxy to the registry.  <pre>   $on_registry-&gt;( $registry );
    </pre> <p>Note that in the case that the server does not permit access to the registry or an error occurs while requesting it, this is invoked with an empty list.</p>  <pre>   $on_registry-&gt;();
    </pre> </dd> 
<dt>version_minor_min =&gt; INT</dt> 
<dd>Optional minimum minor version to negotiate with the server. This can be used to require a higher minimum version than the client module itself supports, in case the application requires features in a newer version than that.</dd>
</dl> <h2>SUBCLASSING METHODS</h2>
<p>These methods are intended for implementation classes to override.</p> <h3>new_future</h3>
<pre>   $f = $client-&gt;new_future;
</pre>
<p>Returns a new Future instance for basing asynchronous operations on.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
