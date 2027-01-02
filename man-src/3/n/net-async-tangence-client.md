---
title: "Net::Async::Tangence::Client(3)"
name: "net-async-tangence-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-tangence-client/"
description: "\"Net::Async::Tangence::Client\" – connect to a \"Tangence\" server using \"IO::Async\""
---

<p>&quot;Net::Async::Tangence::Client&quot; – connect to a &quot;Tangence&quot; server using &quot;IO::Async&quot;</p> <h2>DESCRIPTION</h2>
<p>This subclass of Net::Async::Tangence::Protocol connects to a Tangence server, allowing the client program to access exposed objects in the server. It is a concrete implementation of the &quot;Tangence::Client&quot; mixin.</p>
<p>The following documentation concerns this specific implementation of the client; for more general information on the &quot;Tangence&quot;-specific parts of this class, see instead the documentation for Tangence::Client.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p>
<dl> 
<dt>identity =&gt; STRING</dt> 
<dd>The identity string to send to the server.</dd> 
<dt>on_error =&gt; STRING or CODE</dt> 
<dd>Default error-handling policy for method calls. If set to either of the strings &quot;carp&quot; or &quot;croak&quot; then a CODE ref will be created that invokes the given function from &quot;Carp&quot;; otherwise must be a CODE ref.</dd>
</dl> <h2>METHODS</h2>
<p>The following methods documented with a trailing call to &quot;-&gt;get&quot; return Future instances.</p> <h3>connect_url</h3>
<pre>   $rootobj = $client-&gt;connect_url( $url, %args )-&gt;get
</pre>
<p>Connects to a &quot;Tangence&quot; server at the given URL. The returned Future will yield the root object proxy once it has been obtained.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>on_registry =&gt; CODE</dt> 
 
<dt>on_root =&gt; CODE</dt> 
<dd>Invoked once the registry and root object proxies have been obtained from the server. See the documentation the Tangence::Client &quot;tangence_connected&quot; method.</dd> 
<dt>family =&gt; STRING</dt> 
<dd>Optional. May be set to &quot;inet4&quot; or &quot;inet6&quot; to force IPv4 or IPv6 if relevant. Ignored by &quot;exec:&quot; and &quot;unix:&quot; schemes.</dd>
</dl>
<p>The following URL schemes are recognised:</p>
<ul> <li>exec <p>Directly executes the server as a child process. This is largely provided for testing purposes, as the server will only run for this one client; it will exit when the client disconnects.</p>  <pre> exec:///path/to/command?with+arguments
    </pre> <p>The URL's path should point to the required command, and the query string will be split on &quot;+&quot; signs and used as the arguments. The authority section of the URL will be ignored, so may be left empty.</p> </li> <li>sshexec <p>A convenient wrapper around the &quot;exec&quot; scheme, to connect to a server running remotely via <i>ssh</i>.</p>  <pre> sshexec://host/path/to/command?with+arguments
    </pre> <p>The URL's authority section will give the SSH server (and optionally username), and the path and query sections will be used as for &quot;exec&quot;.</p> <p>(This scheme is also available as &quot;ssh&quot;, though this name is now deprecated)</p> </li> <li>tcp <p>Connects to a server via a TCP socket.</p>  <pre> tcp://host:port/
    </pre> <p>The URL's authority section will be used to give the server's hostname and port number. The other sections of the URL will be ignored.</p> </li> <li>unix <p>Connects to a server via a UNIX local socket.</p>  <pre> unix:///path/to/socket
    </pre> <p>The URL's path section will give the path to the local socket. The other sections of the URL will be ignored.</p> </li> <li>sshunix <p>Connects to a server running remotely via a UNIX socket over <i>ssh</i>.</p>  <pre> sshunix://host/path/to/socket
    </pre> <p>(This is implemented by running <i>perl</i> remotely and sending it a tiny self-contained program that connects STDIN/STDOUT to the given UNIX socket path. It requires that the server has <i>perl</i> at least version 5.6 available in the path simply as &quot;perl&quot;)</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
