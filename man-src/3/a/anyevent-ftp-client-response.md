---
title: "AnyEvent::FTP::Client::Response(3)"
name: "anyevent-ftp-client-response"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-client-response/"
description: "AnyEvent::FTP::Client::Response – Response class for asynchronous ftp client"
---

<p>AnyEvent::FTP::Client::Response – Response class for asynchronous ftp client</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>DESCRIPTION</h2>
<p>Instances of this class get sent to condition variables returned by commands in AnyEvent::FTP::Client.</p> <h2>SUPER CLASS</h2>
<p>AnyEvent::FTP::Response</p> <h2>METHODS</h2> <h3>get_address_and_port</h3>
<pre> my($ip, $port) = $res-&gt;get_address_and_port
</pre>
<p>This method is used to parse the response to the &quot;PASV&quot; command to extract the IP address and port number.</p> <h3>get_dir</h3>
<pre> my $dir = $res-&gt;get_dir
</pre>
<p>This method is used to extract the path from a response to the &quot;PWD&quot; command. It returns the path as a simple string.</p> <h3>get_file</h3>
<pre> my $filename = $res-&gt;get_file;
</pre>
<p>Returns the filename from a response to the &quot;STOU&quot; command.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
