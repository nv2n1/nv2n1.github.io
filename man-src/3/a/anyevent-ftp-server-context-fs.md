---
title: "AnyEvent::FTP::Server::Context::FS(3)"
name: "anyevent-ftp-server-context-fs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-context-fs/"
description: "AnyEvent::FTP::Server::Context::FS – FTP server context that uses real file system (no transfers)"
---

<p>AnyEvent::FTP::Server::Context::FS – FTP server context that uses real file system (no transfers)</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyEvent::FTP::Server;
 
 my $server = AnyEvent::FTP::Server-&gt;new(
   default_context =&gt; 'AnyEvent::FTP::Server::Context::FS',
 );</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for AnyEvent::FTP::Server::Context::FSRO and AnyEvent::FTP::Server::Context::FSRW.</p> <h2>ROLES</h2>
<p>This class consumes these roles:</p>
<ul> <li>AnyEvent::FTP::Server::Role::Auth</li> <li>AnyEvent::FTP::Server::Role::Help</li> <li>AnyEvent::FTP::Server::Role::Old</li> <li>AnyEvent::FTP::Server::Role::Type</li>
</ul> <h2>ATTRIBUTES</h2> <h3>cwd</h3>
<pre> my $dir = $context-&gt;cwd;
</pre>
<p>The current working directory as a string.</p> <h3>rename_from</h3>
<pre> my $filename = $context-E&lt;gt&gt;rename_from;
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

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
