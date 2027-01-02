---
title: "AnyEvent::FTP::Server::Connection(3)"
name: "anyevent-ftp-server-connection"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-connection/"
description: "AnyEvent::FTP::Server::Connection – FTP Server connection class"
---

<p>AnyEvent::FTP::Server::Connection – FTP Server connection class</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>METHODS</h2> <h3>close</h3>
<pre> $conn-&gt;close;
</pre>
<p>Emits a close signal.</p> <h3>context</h3>
<pre> my $context_obj = $conn-&gt;context;
</pre>
<p>Required to be specified by the constructor and readonly - this is the context object.</p> <h3>ip</h3>
<pre> my $ip = $conn-&gt;ip;
</pre>
<p>Required to be specified by the constructor and readonly - this is the IP address.</p> <h3>process_request</h3>
<pre> $conn-&gt;process_request($line);
</pre>
<p>Process a single request. Returns the connection object ($conn).</p> <h3>send_response</h3>
<pre> $conn-&gt;send_response($res)
 $conn-&gt;send_response($code, $message)
</pre>
<p>Sends the response. Returns the connection object ($conn).</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
