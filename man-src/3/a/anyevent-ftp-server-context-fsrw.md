---
title: "AnyEvent::FTP::Server::Context::FSRW(3)"
name: "anyevent-ftp-server-context-fsrw"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-context-fsrw/"
description: "AnyEvent::FTP::Server::Context::FSRW – FTP Server client context class with full read/write access"
---

<p>AnyEvent::FTP::Server::Context::FSRW – FTP Server client context class with full read/write access</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyEvent::FTP::Server;
 
 my $server = AnyEvent::FTP::Server-&gt;new(
   default_context =&gt; 'AnyEvent::FTP::Server::Context::FSRW',
 );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a context for AnyEvent::FTP::Server which uses the actual filesystem to provide storage.</p> <h2>SUPER CLASS</h2>
<p>This class inherits from</p>
<p>AnyEvent::FTP::Server::Context::FS</p> <h2>ROLES</h2>
<p>This class consumes these roles:</p>

<p>AnyEvent::FTP::Server::Role::TransferPrep</p> <h2>COMMANDS</h2>
<p>In addition to the commands provided by the above roles, and super class, this context provides these FTP commands:</p>
<dl> 
<dt>RETR</dt> 
 
<dt>NLST</dt> 
 
<dt>LIST</dt> 
 
<dt>STOR</dt> 
 
<dt>APPE</dt> 
 
<dt>STOU</dt> 

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
