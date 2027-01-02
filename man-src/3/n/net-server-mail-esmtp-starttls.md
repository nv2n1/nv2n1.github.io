---
title: "Net::Server::Mail::ESMTP::STARTTLS(3)"
name: "net-server-mail-esmtp-starttls"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-mail-esmtp-starttls/"
description: "Net::Server::Mail::ESMTP::STARTTLS – A module to support the STARTTLS command in Net::Server::Mail::ESMTP"
---

<p>Net::Server::Mail::ESMTP::STARTTLS – A module to support the STARTTLS command in Net::Server::Mail::ESMTP</p> <h2>SYNOPSIS</h2>
<pre><code>   use strict;
   use Net::Server::Mail::ESMTP;
   my @local_domains = qw(example.com example.org);
   my $server = IO::Socket::INET-&gt;new( Listen =&gt; 1, LocalPort =&gt; 25 );
   my $conn;
   while($conn = $server-&gt;accept)
   {
       my $esmtp = Net::Server::Mail::ESMTP-&gt;new(
            socket =&gt; $conn,
            SSL_config =&gt; {
                SSL_cert_file =&gt; 'your_cert.pem',
                SSL_key_file =&gt; 'your_key.key',
                # Any other options taken by IO::Socket::SSL
            }
       );
       
       # activate some extensions
       $esmtp-&gt;register('Net::Server::Mail::ESMTP::STARTTLS');
       
       # adding optional STARTTLS handler
       $esmtp-&gt;set_callback(STARTTLS =&gt; \&amp;tls_started);
       $esmtp-&gt;process();
       $conn-&gt;close();
   }
   
   sub tls_started {
       my ($session) = @_;
       # Now, allow authentication
       $session-&gt;register('Net::Server::Mail::ESMTP::AUTH');
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module conducts a TLS handshake with the client upon receiving the STARTTLS command. It uses IO::Socket::SSL, requiring 1.831+, to perform the handshake and secure traffic.</p>
<p>An additional option, SSL_config, is passed to Net::Server::Mail::ESMTP's constructor. It contains options for IO::Socket::SSL's constructor. Please refer to IO::Socket::SSL's perldoc for details.</p> <h2>SEE ALSO</h2>
<p>Please, see Net::Server::Mail</p> <h2>AUTHOR</h2>
<p>This module has been written by Xavier Guimard &lt;x.guimard@free.fr&gt; using libs written by:</p>
<dl> 
<dt>Mytram &lt;rmytram@gmail.com&gt;</dt> 
 
<dt>Dan Moore &quot;&lt;dan at moore.cx&gt;&quot;</dt> 

</dl> <h2>AVAILABILITY</h2>
<p>Available on CPAN.</p>
<p>anonymous Git repository:</p>
<p>git clone git://github.com/rs/net-server-mail.git</p>
<p>Git repository on the web:</p>
<p>&lt;https://github.com/rs/net-server-mail&gt;</p> <h2>BUGS</h2>
<p>Please use CPAN system to report a bug (http://rt.cpan.org/).</p> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright (C) 2009 - Dan Moore &lt;dan at moore.cx&gt;</dt> 
 
<dt>Copyright (C) 2013 - Mytram &lt;rmytram@gmail.com&gt;</dt> 
 
<dt>Copyright (C) 2013 - Xavier Guimard &lt;x.guimard@free.fr&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
