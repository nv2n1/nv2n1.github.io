---
title: "AnyEvent::FTP::Server::UnambiguousResponseEncoder(3)"
name: "anyevent-ftp-server-unambiguousresponseencoder"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-unambiguousresponseencoder/"
description: "AnyEvent::FTP::Server::UnambiguousResponseEncoder – Server response encoder that encodes responses so they cannot be confused"
---

<p>AnyEvent::FTP::Server::UnambiguousResponseEncoder – Server response encoder that encodes responses so they cannot be confused</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyEvent::FTP::Server::UnambiguousResponseEncoder;
 my $encoder = AnyEvent::FTP::Server::UnambiguousResponseEncoder-&gt;new;
 # encode a FTP welcome message
 my $message = $encoder-&gt;encode(220, 'welcome to myftpd');</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class are used to encode responses which are returned to the client from the server.</p> <h2>METHODS</h2> <h3>encode</h3>
<pre> my $str = $encoder-&gt;encode( $res );
 my $str = $encoder-&gt;encode( $code, $message );
</pre>
<p>Returns the encoded message. You can pass in either a AnyEvent::FTP::Response object, or a code message pair.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
