---
title: "Mail::DKIM::DNS(3)"
name: "mail-dkim-dns"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-dns/"
description: "Mail::DKIM::DNS – performs DNS queries for Mail::DKIM"
---

<p>Mail::DKIM::DNS – performs DNS queries for Mail::DKIM</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>DESCRIPTION</h2>
<p>This is the module that performs DNS queries for Mail::DKIM.</p> <h2>CONFIGURATION</h2>
<p>This module has a couple configuration settings that the caller may want to use to customize the behavior of this module.</p> <h3>$Mail::DKIM::DNS::TIMEOUT</h3>
<p>This global variable specifies the maximum amount of time (in seconds) to wait for a single DNS query to complete. The default is 10.</p> <h3><b>Mail::DKIM::DNS::resolver()</b></h3>
<p>Use this global subroutine to get or replace the instance of Net::DNS::Resolver that Mail::DKIM uses. If set to undef (the default), then a brand new default instance of Net::DNS::Resolver will be created the first time a DNS query is needed.</p>
<p>You will call this subroutine if you want to specify non-default options to Net::DNS::Resolver, such as different timeouts, or to enable use of a persistent socket. For example:</p>

<pre>  # first, construct a custom DNS resolver
  my $res = Net::DNS::Resolver-&gt;new(
                    udp_timeout =&gt; 3, tcp_timeout =&gt; 3, retry =&gt; 2,
                 );
  $res-&gt;udppacketsize(1240);
  $res-&gt;persistent_udp(1);
  # then, tell Mail::DKIM to use this resolver
  Mail::DKIM::DNS::resolver($res);
</pre> <h3><b>Mail::DKIM::DNS::enable_EDNS0()</b></h3>
<p>This is a convenience subroutine that will construct an appropriate DNS resolver that uses EDNS0 (Extension mechanisms for DNS) to support large DNS replies, and configure Mail::DKIM to use it. (As such, it should NOT be used in conjunction with the <b>resolver()</b> subroutine described above.)</p>

<pre>  Mail::DKIM::DNS::enable_EDNS0();
</pre>
<p>Use of EDNS0 is recommended, since it reduces the need for falling back to TCP when dealing with large DNS packets. However, it is not enabled by default because some Internet firewalls which do deep inspection of packets are not able to process EDNS0-enabled packets. When there is a firewall on a path to a DNS resolver, the EDNS0 feature should be specifically tested before enabling.</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
