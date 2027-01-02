---
title: "Net::Server::Mail::ESMTP::XFORWARD(3)"
name: "net-server-mail-esmtp-xforward"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-mail-esmtp-xforward/"
description: "Net::Server::Mail::ESMTP::XFORWARD – A module to add support to the XFORWARD command in Net::Server::Mail::ESMTP"
---

<p>Net::Server::Mail::ESMTP::XFORWARD – A module to add support to the XFORWARD command in Net::Server::Mail::ESMTP</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Server::Mail::ESMTP;
    
    my @local_domains = qw(example.com example.org);
    my $server = IO::Socket::INET-&gt;new( Listen =&gt; 1, LocalPort =&gt; 25 );
    
    my $conn;
    while($conn = $server-&gt;accept)
    {
        my $esmtp = Net::Server::Mail::ESMTP-&gt;new( socket =&gt; $conn );
        
        # activate XFORWARD extension if remote client is localhost
        $esmtp-&gt;register('Net::Server::Mail::ESMTP::XFORWARD')
           if($server-&gt;get_property('peeraddr') =~ /^127/);
        # adding some handlers
        $esmtp-&gt;set_callback(RCPT =&gt; \&amp;validate_recipient);
        # adding XFORWARD handler
        $esmtp-&gt;set_callback(XFORWARD =&gt; \&amp;xforward);
        $esmtp-&gt;process();
        $conn-&gt;close();
    }
    
    sub xforward {
        my $self = shift;
        # Reject non IPV4 addresses
        return 0 unless( $self-&gt;get_forwarded_address =~ /^\d+\.\d+\.\d+\.\d+$/ );
        1;
    }
    
    sub validate_recipient
    {
        my($session, $recipient) = @_;
        my $domain;
        if($recipient =~ /\@(.*)&gt;\s*$/)
        {
            $domain = $1;
        }
        if(not defined $domain)
        {
            return(0, 513, 'Syntax error.');
        }
        elsif(not(grep $domain eq $_, @local_domains) &amp;&amp; $session-&gt;get_forwarded_addr != "10.1.1.1")
        {
            return(0, 554, "$recipient: Recipient address rejected: Relay access denied");
        }
    
        return(1);
    }</code></pre><h2>DESCRIPTION</h2>
<p>When using a Net::Server::Mail::ESMTP script inside a MTA and not in front of Internet, values like client IP address are not accessible to the script and when the script returns mail to another instance of smtpd daemon, it logs &quot;localhost&quot; as incoming address. To solve this problem, some administrators use the XFORWARD command. This module gives the ability to read and store XFORWARD information.</p> <h3>METHODS</h3>
<p>These methods return the values set by the upstream MTA without modifying them so they can be set to undef or &quot;[UNVAILABLE]&quot;. See Postfix documentation for more.</p>
<ul> <li>get_forwarded_values : returns a hash reference containing all values forwarded (keys in lower case).</li> <li>get_forwarded_name : returns the up-stream hostname. The hostname may be a non-DNS hostname.</li> <li>get_forwarded_address : returns the up-stream network address. Address information is not enclosed with []. The address may be a non-IP address.</li> <li>get_forwarded_source : returns LOCAL or REMOTE.</li> <li>get_forwarded_helo : returns the hostname that the up-stream host announced itself. It may be a non-DNS hostname.</li> <li>get_forwarded_proto : returns the mail protocol for receiving mail from the up-stream host. This may be an SMTP or non-SMTP protocol name of up to 64 characters.</li>
</ul> <h2>SEE ALSO</h2>
<p>Net::Server::Mail::ESMTP, &lt;http://www.postfix.org/XFORWARD_README.html&gt;</p> <h2>AUTHOR</h2>
<p>Xavier Guimard, &lt;x.guimard@free.fr&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Xavier Guimard</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.6.4 or, at your option, any later version of Perl 5 you may have available.</p>
