---
title: "Net::Server::Mail::LMTP(3)"
name: "net-server-mail-lmtp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-mail-lmtp/"
description: "Net::Server::Mail::LMTP – A module to implement the LMTP protocol"
---

<p>Net::Server::Mail::LMTP – A module to implement the LMTP protocol</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Server::Mail::LMTP;
    my @local_domains = qw(example.com example.org);
    my $server = IO::Socket::INET-&gt;new( Listen =&gt; 1, LocalPort =&gt; 25 );
    my $conn;
    while($conn = $server-&gt;accept)
    {
        my $esmtp = Net::Server::Mail::LMTP-&gt;new( socket =&gt; $conn );
        # adding some handlers
        $esmtp-&gt;set_callback(RCPT =&gt; \&amp;validate_recipient);
        $esmtp-&gt;set_callback(DATA =&gt; \&amp;queue_message);
        $esmtp-&gt;process();
        $conn-&gt;close();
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
        elsif(not(grep $domain eq $_, @local_domains))
        {
            return(0, 554, "$recipient: Recipient address rejected: Relay access denied");
        }
        return(1);
    }
    sub queue_message
    {
        my($session, $data) = @_;
        my $sender = $session-&gt;get_sender();
        my @recipients = $session-&gt;get_recipients();
        return(0, 554, 'Error: no valid recipients')
            unless(@recipients);
        my $msgid = add_queue($sender, \@recipients, $data)
          or return(0);
        return(1, 250, "message queued $msgid");
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class implement the LMTP (RFC 2033) protocol.</p>
<p>This class inherit from Net::Server::Mail::ESMTP. Please see Net::Server::Mail::ESMTP for documentation of common methods.</p> <h2>EVENTS</h2>
<p>Descriptions of callback who's can be used with set_callback method. All handle takes the Net::Server::Mail::ESMTP object as first argument and specific callback's arguments.</p> <h3>LHLO</h3>
<p>Same as ESMTP EHLO, please see Net::Server::Mail::ESMTP.</p> <h3>DATA</h3>
<p>Override the default DATA event by a per recipient response. It will be called for each recipients with data (in a scalar reference) as first argument followed by the current recipient.</p> <h2>SEE ALSO</h2>
<p>Please, see Net::Server::Mail, Net::Server::Mail::SMTP and Net::Server::Mail::ESMTP.</p> <h2>AUTHOR</h2>
<p>Olivier Poitrey &lt;rs@rhapsodyk.net&gt;</p> <h2>AVAILABILITY</h2>
<p>Available on CPAN.</p>
<p>anonymous Git repository:</p>
<p>git clone git://github.com/rs/net-server-mail.git</p>
<p>Git repository on the web:</p>
<p>&lt;https://github.com/rs/net-server-mail&gt;</p> <h2>BUGS</h2>
<p>Please use CPAN system to report a bug (http://rt.cpan.org/).</p> <h2>LICENCE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 - Olivier Poitrey, 2007 - Xavier Guimard</p>
