---
title: "AnyEvent::FTP::Server::Role::Help(3)"
name: "anyevent-ftp-server-role-help"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-role-help/"
description: "AnyEvent::FTP::Server::Role::Help – Help role for FTP server"
---

<p>AnyEvent::FTP::Server::Role::Help – Help role for FTP server</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<p>Create a context:</p><pre><code> package AnyEvent::FTP::Server::Context::EchoContext;
 
 use Moo;
 
 extends 'AnyEvent::FTP::Server::Context';
 with 'AnyEvent::FTP::Server::Role::Help';
 
 # implement the non-existent echo command
 sub help_echo { 'ECHO &lt;SP&gt; text' }
 
 sub cmd_echo
 {
   my($self, $con, $req) = @_;
   $con-&gt;send_response(211 =&gt; $req-&gt;args);
   $self-&gt;done;
 }
 
 1;</code></pre><p>Start a server with that context:</p><pre><code> % aeftpd --context EchoContext
 ftp://dfzcgohteq:igdcphxled@localhost:59402</code></pre><p>Then connect to that server and test the "HELP" command:</p><pre><code> % telnet localhost 59402
 Trying 127.0.0.1...
 Connected to localhost.
 Escape character is '^]'.
 220 aeftpd dev
 help
 214-The following commands are recognized:
 214-ECHO HELP
 214 Direct comments to devnull@bogus
 help help
 214 Syntax: HELP [&lt;sp&gt; command]
 help echo
 214 Syntax: ECHO &lt;SP&gt; text
 help bogus
 502 Unknown command
 quit
 221 Goodbye
 Connection closed by foreign host.</code></pre><h2>DESCRIPTION</h2>
<p>This role provides a standard FTP &quot;HELP&quot; command. It finds any FTP commands (&quot;cmd_*&quot;) you have defined in your context class and the associated usage functions (&quot;help_*&quot;) and implements the &quot;HELP&quot; command for you.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
