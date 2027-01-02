---
title: "Net::Server::Coro(3)"
name: "net-server-coro"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-coro/"
description: "Net::Server::Coro – A co-operative multithreaded server using Coro"
---

<p>Net::Server::Coro – A co-operative multithreaded server using Coro</p> <h2>SYNOPSIS</h2>
<pre><code>    use Coro;
    use base qw/Net::Server::Coro/;
    __PACKAGE__-&gt;new-&gt;run;
    sub process_request {
       ...
       cede;
       ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>Net::Server::Coro implements multithreaded server for the Net::Server architecture, using Coro and Coro::Socket to make all reads and writes non-blocking. Additionally, it supports non-blocking SSL negotiation.</p> <h2>METHODS</h2>
<p>Most methods are inherited from Net::Server -- see it for further usage details.</p> <h3>new</h3>
<p>Create new Net::Server::Coro object. It accepts these parameters (in addition to Net::Server parameters):</p>
<dl> 
<dt>server_cert</dt> 
<dd>Path to the SSL certificate that the server should use. This can be either relative or absolute path. Defaults to <i>certs/server-cert.pem</i></dd> 
<dt>server_key</dt> 
<dd>Path to the SSL certificate key that the server should use. This can be either relative or absolute path. Defaults to <i>certs/server-key.pem</i></dd>
</dl> <h3>proto_object HOST, PORT, PROTO</h3>
<p>Wraps socket creation, turning all socket types into Net::Server::Proto::Coro objects.</p> <h3>loop</h3>
<p>The main loop uses starts a number of Coro coroutines:</p>
<ul> <li>One for each listening socket.</li> <li>One for each active connection. Since these may respawn on a firlay frequent basis, &quot;async_pool&quot; in Coro is used to maintain a pool of coroutines.</li> <li>An AnyEvent infinite wait, which equates to the &quot;run the event loop.&quot;</li>
</ul> <h3>server_cert [PATH]</h3>
<p>Gets or sets the path of the SSL certificate used by the server.</p> <h3>server_key [PATH]</h3>
<p>Gets or sets the path of the SSL key file used by the server.</p> <h2>DEPENDENCIES</h2>
<p>Coro, AnyEvent, Net::Server</p> <h2>BUGS AND LIMITATIONS</h2>
<p>The client filehandle, socket, and peer information all use Coro::Specific in order to constrain their information to their coroutine. Attempting to access them from a different coroutine will yield possibly unexpected results.</p>
<p>Generally, all those of Coro. Please report any bugs or feature requests specific to Net::Server::Coro to &quot;bug-net-server-coro@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHORS</h2>
<p>Alex Vandiver &quot;&lt;alexmv@bestpractical.com&gt;&quot;; code originally from Audrey Tang &quot;&lt;cpan@audreyt.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 by Audrey Tang &lt;cpan@audreyt.org&gt;</p>
<p>Copyright 2007-2008 by Best Practical Solutions</p>
<p>This software is released under the MIT license cited below.</p> <h3>The &quot;MIT&quot; License</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
