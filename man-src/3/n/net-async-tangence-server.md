---
title: "Net::Async::Tangence::Server(3)"
name: "net-async-tangence-server"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-tangence-server/"
description: "\"Net::Async::Tangence::Server\" – serve \"Tangence\" clients using \"IO::Async\""
---

<p>&quot;Net::Async::Tangence::Server&quot; – serve &quot;Tangence&quot; clients using &quot;IO::Async&quot;</p> <h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Listener accepts Tangence client connections.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p>
<dl> 
<dt>registry =&gt; Tangence::Registry</dt> 
<dd>The Tangence::Registry for the server's objects.</dd>
</dl> <h2>OVERRIDEABLE METHODS</h2>
<p>The following methods are provided but intended to be overridden if the implementing class wishes to provide different behaviour from the default.</p> <h3>conn_rootobj</h3>
<pre>   $rootobj = $server-&gt;conn_rootobj( $conn, $identity )
</pre>
<p>Invoked when a &quot;GETROOT&quot; message is received from the client, this method should return a Tangence::Object as root object for the connection.</p>
<p>The default implementation will return the object with ID 1; i.e. the first object created in the registry.</p> <h3>conn_permits_registry</h3>
<pre>   $allow = $server-&gt;conn_permits_registry( $conn )
</pre>
<p>Invoked when a &quot;GETREGISTRY&quot; message is received from the client on the given connection object. This method should return a boolean to indicate whether the client is allowed to access the object registry.</p>
<p>The default implementation always permits this, but an overridden method may decide to disallow it in some situations. When disabled, a client will not be able to gain access to any serverside objects other than the root object, and (recursively) any other objects returned by methods, events or properties on objects already known. This can be used as a security mechanism.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
