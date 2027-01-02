---
title: "Tangence::Server(3)"
name: "tangence-server"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-server/"
description: "\"Tangence::Server\" – mixin class for building a \"Tangence\" server"
---

<p>&quot;Tangence::Server&quot; – mixin class for building a &quot;Tangence&quot; server</p> <h2>SYNOPSIS</h2>
<p>This class is a mixin, it cannot be directly constructed</p><pre><code>   package Example::Server;
   use base qw( Base::Server Tangence::Server );
   sub new
   {
      my $class = shift;
      my %args = @_;
      my $registry = delete $args{registry};
      my $self = $class-&gt;SUPER::new( %args );
      $self-&gt;registry( $registry );
      return $self;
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
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides mixin to implement a &quot;Tangence&quot; server connection. It should be mixed in to an object used to represent a single connection from a client. It provides a location for the objects in server to store information about the client connection, and coordinates passing messages between the client and the objects in the server.</p>
<p>This is a subclass of Tangence::Stream which provides implementations of the required &quot;handle_request_&quot; methods. A class mixing in &quot;Tangence::Server&quot; must still provide the &quot;write&quot; method required for sending data to the client.</p>
<p>For an example of a class that uses this mixin, see Net::Async::Tangence::ServerProtocol.</p> <h2>PROVIDED METHODS</h2>
<p>The following methods are provided by this mixin.</p> <h3>registry</h3>
<pre>   $server-&gt;registry( $registry )
   $registry = $server-&gt;registry
</pre>
<p>Accessor to set or obtain the Tangence::Registry object for the server.</p> <h2>OVERRIDEABLE METHODS</h2>
<p>The following methods are provided but intended to be overridden if the implementing class wishes to provide different behaviour from the default.</p> <h3>rootobj</h3>
<pre>   $rootobj = $server-&gt;rootobj( $identity )
</pre>
<p>Invoked when a &quot;GETROOT&quot; message is received from the client, this method should return a Tangence::Object as root object for the connection.</p>
<p>The default implementation will return the object with ID 1; i.e. the first object created in the registry.</p> <h3>permit_registry</h3>
<pre>   $allow = $server-&gt;permit_registry
</pre>
<p>Invoked when a &quot;GETREGISTRY&quot; message is received from the client, this method should return a boolean to indicate whether the client is allowed to access the object registry.</p>
<p>The default implementation always permits this, but an overridden method may decide to disallow it in some situations. When disabled, a client will not be able to gain access to any serverside objects other than the root object, and (recursively) any other objects returned by methods, events or properties on objects already known. This can be used as a security mechanism.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
