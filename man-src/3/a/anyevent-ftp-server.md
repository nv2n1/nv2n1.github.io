---
title: "AnyEvent::FTP::Server(3)"
name: "anyevent-ftp-server"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server/"
description: "AnyEvent::FTP::Server – Simple asynchronous ftp server"
---

<p>AnyEvent::FTP::Server – Simple asynchronous ftp server</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyEvent;
 use AnyEvent::FTP::Server;
 
 my $server = AnyEvent::FTP::Server-&gt;new;
 $server-&gt;start;
 AnyEvent-&gt;condvar-&gt;recv;</code></pre><h2>DESCRIPTION</h2>
<p><b>CAUTION</b> AnyEvent::FTP::Server hasn't been audited by anyone, including its author, in order to ensure that it is secure. It is intended to be used primarily in testing the companion client AnyEvent::FTP::Client. It can also be used to write your own context or personality (to use the Net::FTPServer terminology) that use alternate back ends (say a database or memory store) that could theoretically be made to be secure, but you will need to carefully vett both the AnyEvent::FTP::Server code as well as your own customizations before you deploy on the Internet or on an untrusted network.</p>
<p>This class is used for AnyEvent::FTP server instances. Each time a client connects to the server a AnyEvent::FTP::Server::Connection instance is created to manage the TCP connection. Each connection also has a AnyEvent::FTP::Server::Context which defines the behavior or personality of the server, and each context instance keeps track of the current directory, user authentication and authorization status of each connected client.</p> <h2>ATTRIBUTES</h2> <h3>hostname</h3>
<pre> my $hostname = $server-&gt;hostname;
</pre>
<p>Readonly, and should be assigned at the constructor. The hostname to listen on.</p> <h3>port</h3>
<pre> my $port = $server-&gt;port;
</pre>
<p>The port to listen to. Default is 21 - a different port can be assigned at the constructor.</p> <h3>default_context</h3>
<pre> my $context = $server-&gt;default_context;
</pre>
<p>Readonly: the default context class (can be set as a parameter in the constructor).</p> <h3>welcome</h3>
<pre> my($code, $message) = @{ $server-&gt;welcome };
</pre>
<p>The welcome messages as key value pairs. Read only and can be overridden by the constructor.</p> <h3>bindport</h3>
<pre> my $port = $server-&gt;bindport;
 $server-&gt;bindport($port);
</pre>
<p>Retrieves or sets the TCP port to bind to.</p> <h3>inet</h3>
<pre> my $bool = $server-&gt;inet;
</pre>
<p>Readonly (assignable via the constructor). If true, then assume a TCP connection has been established by inet. The default (false) is to start a standalone server.</p> <h2>METHODS</h2> <h3>start</h3>
<pre> $server-&gt;start;
</pre>
<p>Call this method to start the service.</p> <h2>SEE ALSO</h2>
<p>Net::FTPServer</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
