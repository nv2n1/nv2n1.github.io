---
title: "AnyEvent::FTP::Server::Role::Old(3)"
name: "anyevent-ftp-server-role-old"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-role-old/"
description: "AnyEvent::FTP::Server::Role::Old – Role for old archaic FTP server commands"
---

<p>AnyEvent::FTP::Server::Role::Old – Role for old archaic FTP server commands</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<p>Create a context:</p><pre><code> package AnyEvent::FTP::Server::Context::MyContext;
 
 use Moo;
 
 extends 'AnyEvent::FTP::Server::Context';
 with 'AnyEvent::FTP::Server::Role::Old';
 
 1;</code></pre><p>Use archaic FTP commands:</p><pre><code> % telnet localhost 39835
 Trying 127.0.0.1...
 Connected to localhost.
 Escape character is '^]'.
 220 aeftpd dev
 user foo
 331 Password required for foo
 pass bar
 230 User foo logged in
 allo
 202 No storage allocation necessary
 noop
 200 NOOP command successful
 syst
 215 UNIX Type: L8
 quit
 221 Goodbye
 Connection closed by foreign host.</code></pre><h2>DESCRIPTION</h2>
<p>This role provides a bunch of FTP commands that don't really do anything anymore, but some older clients might try to use anyway. If you are writing a context, it is probably a good idea to consume this role rather than implementing these useless commands yourself.</p> <h2>ATTRIBUTES</h2> <h3>syst</h3>
<p>The string returned by the SYST command. This is often &quot;UNIX Type: L8&quot; even if the server isn't actually running on UNIX. That is also the default.</p> <h2>COMMANDS</h2>
<dl> 
<dt>ALLO</dt> 
 
<dt>NOOP</dt> 
 
<dt>SYST</dt> 

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
