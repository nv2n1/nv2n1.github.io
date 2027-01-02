---
title: "AnyEvent::FTP::Server::OS::UNIX(3)"
name: "anyevent-ftp-server-os-unix"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-server-os-unix/"
description: "AnyEvent::FTP::Server::OS::UNIX – UNIX implementations for AnyEvent::FTP"
---

<p>AnyEvent::FTP::Server::OS::UNIX – UNIX implementations for AnyEvent::FTP</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyEvent::FTP::Server::OS::UNIX;
 
 # interface using user fred
 my $unix = AnyEvent::FTP::Server::OS::UNIX-&gt;new('fred');
 $unix-&gt;jail;            # chroot
 $unix-&gt;drop_privileges; # transform into user fred</code></pre><h2>DESCRIPTION</h2>
<p>This class provides some utility functionality for interacting with the UNIX and UNIX like operating systems.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The user's username</p> <h3>uid</h3>
<p>The user's UID</p> <h3>gid</h3>
<p>The user's GID</p> <h3>home</h3>
<p>The user's home directory</p> <h3>shell</h3>
<p>The user's shell</p> <h3>groups</h3>
<p>List of groups (as GIDs) that the user also belongs to.</p> <h2>METHODS</h2> <h3>jail</h3>
<pre> $unix-&gt;jail;
</pre>
<p>&quot;chroot&quot; to the users' home directory. Requires root and the chroot function.</p> <h3>drop_privileges</h3>
<pre> $unix-&gt;drop_privileges;
</pre>
<p>Drop super user privileges</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
