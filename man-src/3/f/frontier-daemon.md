---
title: "Frontier::Daemon(3)"
name: "frontier-daemon"
section: "3"
letter: "f"
url: "/docs/linux/man/3-frontier-daemon/"
description: "Frontier::Daemon – receive Frontier XML RPC requests"
---

<p>Frontier::Daemon – receive Frontier XML RPC requests</p> <h2>SYNOPSIS</h2>
<pre><code> use Frontier::Daemon;
 Frontier::Daemon-&gt;new(methods =&gt; {
     'rpcName' =&gt; \&amp;sub_name,
        ...
     });</code></pre><h2>DESCRIPTION</h2>
<p><i>Frontier::Daemon</i> is an HTTP/1.1 server that listens on a socket for incoming requests containing Frontier XML RPC2 method calls. <i>Frontier::Daemon</i> is a subclass of <i>HTTP::Daemon</i>, which is a subclass of <i>IO::Socket::INET</i>.</p>
<p><i>Frontier::Daemon</i> takes a `&quot;methods&quot;' parameter, a hash that maps an incoming RPC method name to reference to a subroutine.</p>
<p><i>Frontier::Daemon</i> takes a `&quot;use_objects&quot;' parameter that if set to a non-zero value will convert incoming &lt;int&gt;, &lt;i4&gt;, &lt;float&gt;, and &lt;string&gt; values to objects instead of scalars. See <b>int()</b>, <b>float()</b>, and <b>string()</b> in Frontier::RPC2 for more details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>HTTP::Daemon</b>(3), <b>IO::Socket::INET</b>(3), <b>Frontier::RPC2</b>(3)</p>
<p>&lt;http://www.scripting.com/frontier5/xml/code/rpc.html&gt;</p> <h2>AUTHOR</h2>
<p>Ken MacLeod &lt;ken@bitsko.slc.ut.us&gt;</p>
