---
title: "AnyEvent::FTP(3)"
name: "anyevent-ftp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp/"
description: "AnyEvent::FTP – Simple asynchronous FTP client and server"
---

<p>AnyEvent::FTP – Simple asynchronous FTP client and server</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> # For the client
 use AnyEvent::FTP::Client;
 
 # For the server
 use AnyEvent::FTP::Server;</code></pre><h2>DESCRIPTION</h2>
<p>This distribution provides client and server implementations for File Transfer Protocol (FTP) in an AnyEvent environment. For the specific interfaces, see AnyEvent::FTP::Client and AnyEvent::FTP::Server for details.</p>
<p>Before each release, AnyEvent::FTP::Client is tested against these FTP servers using the &quot;t/client_*.t&quot; tests that come with this distribution:</p>
<dl> 
<dt>Proftpd</dt> 
 
<dt>wu-ftpd</dt> 
 
<dt>Net::FTPServer</dt> 
 
<dt>vsftpd</dt> 
 
<dt>Pure-FTPd</dt> 
 
<dt>bftpd</dt> 
 
<dt>AnyEvent::FTP::Server</dt> 

</dl>
<p>The client code is also tested less frequently against these FTP servers:</p>
<dl> 
<dt>NcFTPd</dt> 
 
<dt>Microsoft IIS</dt> 

</dl>
<p>It used to also be tested against the VMS ftp server, so it was verified to work with it, at least at one point. However, I no longer have access to that server.</p> <h2>BUNDLED FILES</h2>
<p>This distribution comes bundled with &quot;ls&quot; from the old Perl Power Tools &lt;https://metacpan.org/release/ppt&gt; project. This is only used on &quot;MSWin32&quot; if this command is not found in the path, as it is frequently not available on that platform</p>
<p>The Perl implementation of &quot;ls&quot; was written by Mark Leighton Fisher of Thomson Consumer Electronics, <i>fisherm@tce.com</i>.</p>
<p>That program is free and open software. You may use, modify, distribute, and sell it program (and any modified variants) in any way you wish, provided you do not restrict others from doing the same.</p> <h2>SEE ALSO</h2>
<ul> <li>AnyEvent::FTP::Client</li> <li>AnyEvent::FTP::Server</li> <li>Net::FTP</li> <li>Net::FTPServer</li> <li>AnyEvent</li> <li>RFC 959 FILE TRANSFER PROTOCOL &lt;http://tools.ietf.org/html/rfc959&gt;</li> <li>RFC 2228 FTP Security Extensions &lt;http://tools.ietf.org/html/rfc2228&gt;</li> <li>RFC 2640 Internationalization of the File Transfer Protocol &lt;http://tools.ietf.org/html/rfc2640&gt;</li> <li>RFC 2773 Encryption using KEA and SKIPJACK &lt;http://tools.ietf.org/html/rfc2773&gt;</li> <li>RFC 3659 Extensions to FTP &lt;http://tools.ietf.org/html/rfc3659&gt;</li> <li>RFC 5797 FTP Command and Extension Registry &lt;http://tools.ietf.org/html/rfc5797&gt;</li> <li>&lt;http://cr.yp.to/ftp.html&gt;</li> <li>&lt;http://en.wikipedia.org/wiki/List_of_FTP_server_return_codes&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
