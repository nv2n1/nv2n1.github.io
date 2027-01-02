---
title: "AnyEvent::FTP::Server::Role::TransferPrep(3)"
name: "anyevent-ftp-server-role-transferprep"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-role-transferprep/"
description: "AnyEvent::FTP::Server::Role::TransferPrep – Interface for PASV, PORT and REST commands"
---

<p>AnyEvent::FTP::Server::Role::TransferPrep – Interface for PASV, PORT and REST commands</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> package AnyEvent::FTP::Server::Context::MyContext;
 
 use Moo;
 extends 'AnyEvent::FTP::Server::Context';
 with 'AnyEvent::FTP::Server::Role::TransferPrep';</code></pre><h2>DESCRIPTION</h2>
<p>This role provides the FTP transfer preparation commands &quot;PORT&quot;, &quot;PASV&quot; and &quot;REST&quot; to your FTP server context. It isn't really useful by itself, and needs a transfer role, like AnyEvent::FTP::Server::Role::TransferFetch or AnyEvent::FTP::Server::Role::TransferPut.</p> <h2>ATTRIBUTES</h2> <h3>data</h3>
<pre> my $connection = $context-&gt;data
</pre>
<p>The data connection prepared from the FTP &quot;PASV&quot; or &quot;PORT&quot; command. This is an AnyEvent::Handle.</p> <h3>restart_offset</h3>
<pre> my $offset = $context-&gt;restart_offset;
</pre>
<p>The offset specified in the last FTP &quot;REST&quot; command. This should be a positive integer.</p> <h2>METHODS</h2> <h3>clear_data</h3>
<pre> $context-&gt;clear_data;
</pre>
<p>Clears the &quot;data&quot; and &quot;restart_offset&quot; attributes.</p> <h2>COMMANDS</h2>
<dl> 
<dt>PASV</dt> 
 
<dt>PORT</dt> 
 
<dt>REST</dt> 

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
