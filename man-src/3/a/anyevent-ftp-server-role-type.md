---
title: "AnyEvent::FTP::Server::Role::Type(3)"
name: "anyevent-ftp-server-role-type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-role-type/"
description: "AnyEvent::FTP::Server::Role::Type – Type role for FTP server"
---

<p>AnyEvent::FTP::Server::Role::Type – Type role for FTP server</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> package AnyEvent::FTP::Server::Context::MyContext;
 
 use Moo;
 extends 'AnyEvent::FTP::Server::Context';
 with 'AnyEvent::FTP::Server::Role::Type';</code></pre><h2>DESCRIPTION</h2>
<p>This role provides an interface for the FTP &quot;TYPE&quot; command.</p> <h2>ATTRIBUTES</h2> <h3>type</h3>
<pre> my $type = $context-&gt;type;
 $context-&gt;type('A');
 $context-&gt;type('I');
</pre>
<p>The current transfer type 'A' for ASCII and I for binary.</p> <h2>COMMANDS</h2>
<dl> 
<dt>TYPE</dt> 

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
