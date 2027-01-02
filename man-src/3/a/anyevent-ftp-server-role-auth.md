---
title: "AnyEvent::FTP::Server::Role::Auth(3)"
name: "anyevent-ftp-server-role-auth"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-role-auth/"
description: "AnyEvent::FTP::Server::Role::Auth – Authentication role for FTP server"
---

<p>AnyEvent::FTP::Server::Role::Auth – Authentication role for FTP server</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<p>In your context:</p><pre><code> package AnyEvent::FTP::Server::Context::MyContext;
 
 use Moo;
 extends 'AnyEvent::FTP::Server::Context';
 with 'AnyEvent::FTP::Server::Role::Auth';
 
 has '+unauthenticated_safe_commands' =&gt; (
   default =&gt; sub { [ qw( USER PASS HELP QUIT FOO ) ] },
 );
 
 # this command is deemed safe pre auth by
 # unauthenticated_safe_commands
 sub cmd_foo
 {
   my($self, $con, $req) = @_;
   $con-&gt;send_response(211 =&gt; 'Here to stay');
   $self-&gt;done;
 }
 
 # this command can pnly be executed after
 # authentication
 sub cmd_bar
 {
   my($self, $con, $req) = @_;
   $con-&gt;send_response(211 =&gt; 'And another thing');
   $self-&gt;done;
 }</code></pre><p>Then when you create your server object:</p><pre><code> use AnyEvent:FTP::Server;
 
 my $server = AnyEvent::FTP::Server-&gt;new;
 $server-&gt;on_connect(sub {
   # $con isa AnyEvent::FTP::Server::Connection
   my $con = shift;
   # $context isa AnyEvent::FTP::Server::Context::MyContext
   my $context = $con-&gt;context;
 
   # allow login from user 'user' with password 'secret'
   $context-&gt;authenticator(sub {
     my($user, $pass) = @_;
     return $user eq 'user' &amp;&amp; $pass eq 'secret';
   });
 
   # make the client wait 5 seconds if they enter a
   # bad username / password
   $context-&gt;bad_authentication_delay(5);
 });</code></pre><h2>DESCRIPTION</h2>
<p>This role provides an authentication interface for your AnyEvent::FTP::Server context.</p> <h2>ATTRIBUTES</h2> <h3>user</h3>
<p>The user specified by the last FTP &quot;USER&quot; command.</p> <h3>authenticated</h3>
<p>True if the user has successfully logged in.</p> <h3>authenticator</h3>
<p>Sub ref used to check username password combinations. By default all authentication requests are refused.</p> <h3>bad_authentication_delay</h3>
<p>Number of seconds to wait after a bad login attempt.</p> <h3>unauthenticated_safe_commands</h3>
<p>List of the commands that are safe to execute before the user has authenticated. The default is USER, PASS, HELP and QUIT</p> <h2>METHODS</h2> <h3>auth_command_check_hook</h3>
<pre> $context-&gt;auth_command_check_hook($connection, $command);
</pre>
<p>This hook checks that any commands executed by the client before authentication are in the &quot;authenticated_safe_commands&quot; list.</p> <h2>COMMANDS</h2>
<dl> 
<dt>USER</dt> 
 
<dt>PASS</dt> 

</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
