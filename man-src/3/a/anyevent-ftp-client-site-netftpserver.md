---
title: "AnyEvent::FTP::Client::Site::NetFtpServer(3)"
name: "anyevent-ftp-client-site-netftpserver"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-client-site-netftpserver/"
description: "AnyEvent::FTP::Client::Site::NetFtpServer – Site specific commands for Net::FTPServer"
---

<p>AnyEvent::FTP::Client::Site::NetFtpServer – Site specific commands for Net::FTPServer</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyEvent::FTP::Client;
 my $client = AnyEvent::FTP::Client-&gt;new;
 $client-&gt;connect('ftp://netftpserver')-&gt;cb(sub {
   $client-&gt;site-&gt;net_ftp_server-&gt;version-&gt;cb(sub {
     my($res) = @_;
     # $res isa AnyEvent::FTP::Client::Response where
     # the message includes the server version
   });
 });</code></pre><h2>DESCRIPTION</h2>
<p>This class provides the &quot;SITE&quot; specific commands for Net::FTPServer.</p> <h2>METHODS</h2> <h3>version</h3>
<pre> $client-&gt;site-&gt;net_ftp_server-&gt;version
</pre>
<p>Get the Net::FTPServer version.</p> <h2>CAVEATS</h2>
<p>Other &quot;SITE&quot; commands supported by Net::FTPServer, but not implemented by this class include:</p>
<dl> 
<dt>SITE ALIAS</dt> 
 
<dt>SITE ARCHIVE</dt> 
 
<dt>SITE CDPATH</dt> 
 
<dt>SITE CHECKMETHOD</dt> 
 
<dt>SITE CHECKSUM</dt> 
 
<dt>SITE EXEC</dt> 
 
<dt>SITE IDLE</dt> 
 
<dt>SITE SYNC</dt> 

</dl>
<p>patches that include tests are welcome.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
