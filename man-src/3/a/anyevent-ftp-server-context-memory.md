---
title: "AnyEvent::FTP::Server::Context::Memory(3)"
name: "anyevent-ftp-server-context-memory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-context-memory/"
description: "AnyEvent::FTP::Server::Context::Memory – FTP Server client context class with full read/write access"
---

<p>AnyEvent::FTP::Server::Context::Memory – FTP Server client context class with full read/write access</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyEvent::FTP::Server;
 
 my $server = AnyEvent::FTP::Server-&gt;new(
   default_context =&gt; 'AnyEvent::FTP::Server::Context::Memory',
 );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a context for AnyEvent::FTP::Server which uses memory to provide storage. Once the server process terminates, all data stored is lost.</p>
<p>Note that this implementation is incomplete.</p> <h2>ROLES</h2>
<p>This class consumes these roles:</p>
<ul> <li>AnyEvent::FTP::Server::Role::Auth</li> <li>AnyEvent::FTP::Server::Role::Help</li> <li>AnyEvent::FTP::Server::Role::Old</li> <li>AnyEvent::FTP::Server::Role::Type</li>
</ul> <h2>ATTRIBUTES</h2> <h3>store</h3>
<p>Has containing the directory tree for the context.</p> <h3>cwd</h3>
<p>The current working directory for the context. This will be an Path::Class::Dir.</p> <h3>find</h3>
<p>Returns the hash (for directory) or scalar (for file) of a file in the filesystem.</p> <h3>rename_from</h3>
<pre> my $filename = $context-&gt;rename_from;
</pre>
<p>The filename specified by the last FTP &quot;RNFR&quot; command.</p> <h2>COMMANDS</h2>
<p>In addition to the commands provided by the above roles, this context provides these FTP commands:</p>
<dl> 
<dt>CWD</dt> 
 
<dt>CDUP</dt> 
 
<dt>PWD</dt> 
 
<dt>SIZE</dt> 
 
<dt>MKD</dt> 
 
<dt>RMD</dt> 
 
<dt>DELE</dt> 
 
<dt>RNFR</dt> 
 
<dt>RNTO</dt> 
 
<dt>STAT</dt> 
 
<dt>NLST</dt> 

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
