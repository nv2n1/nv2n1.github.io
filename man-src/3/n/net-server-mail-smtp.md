---
title: "Net::Server::Mail::SMTP(3)"
name: "net-server-mail-smtp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-mail-smtp/"
description: "Net::Server::Mail::SMTP – A module to implement the SMTP protocol"
---

<p>Net::Server::Mail::SMTP – A module to implement the SMTP protocol</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Server::Mail::SMTP;
    my @local_domains = qw(example.com example.org);
    my $server = IO::Socket::INET-&gt;new( Listen =&gt; 1, LocalPort =&gt; 25 );
    my $conn;
    while($conn = $server-&gt;accept)
    {
        my $smtp = Net::Server::Mail::SMTP-&gt;new( socket =&gt; $conn );
        $smtp-&gt;set_callback(RCPT =&gt; \&amp;validate_recipient);
        $smtp-&gt;set_callback(DATA =&gt; \&amp;queue_message);
        $smtp-&gt;process();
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
<p>This class implement the SMTP (RFC 821) protocol. Notice that it don't implement the extension mechanism introduce in RFC 2821. You have to use Net::Server::Mail::ESMTP if you want this capability.</p>
<p>This class inherit from Net::Server::Mail. Please see Net::Server::Mail for documentation of common methods.</p> <h2>METHODS</h2>
<p>SMTP specific methods.</p> <h3>get_sender</h3>
<p>Returns the sender of the current session. Return undefined if the reverse path step is not complete.</p> <h3>get_recipients</h3>
<p>Returns the list of recipients supplied by client. Returns undef if forward_path step is not engaged. Returns an empty list if not recipients succeed.</p> <h2>EVENTS</h2>
<p>Descriptions of callback who's can be used with set_callback method. All handle takes the Net::Server::Mail::SMTP object as first argument and specific callback's arguments.</p> <h3>HELO</h3>
<p>Takes the hostname given as argument. Engage the reverse path step on success.</p>

<pre>    sub helo_handle
    {
        my($session, $hostname) = @_;
        if($hostname eq 'localhost')
        {
            return(0, 553, q(I don't like this hostname, try again.));
        }
        # don't forgot to return a success reply if you are happy with
        # command's value
        return 1;
    }
</pre> <h3>NOOP</h3>
<p>This handler takes no argument</p> <h3>EXPN</h3>
<p>Command not yet implemented.</p>
<p>Handler takes address as argument.</p> <h3>EXPN</h3>
<p>Command not implemented, deprecated by RFC 2821</p>
<p>Handler takes no argument.</p> <h3>VRFY</h3>
<p>Command not yet implemented.</p>
<p>Handler takes address as argument.</p> <h3>HELP</h3>
<p>Command not yet implemented.</p>
<p>Handler takes a command name as argument.</p> <h3>MAIL</h3>
<p>Handler takes address as argument. On success, engage the forward path step and keep the given address for later use (get it with <b>get_sender()</b> method).</p> <h3>RCPT</h3>
<p>Handler takes address as argument. On success, engage the mail data path step and push the given address into the recipient list for later use (get it with <b>get_recipients()</b> method).</p> <h3>SEND</h3>
<p>Command not implemented.</p>
<p>Handler takes no argument.</p> <h3>SOML</h3>
<p>Command not implemented.</p>
<p>Handler takes no argument.</p> <h3>SAML</h3>
<p>Command not implemented.</p>
<p>Handler takes no argument.</p> <h3>DATA</h3>
<p>This handler is called after the final . sent by client. It takes data as argument in a scalar reference. You should queue the message and reply with the queue ID.</p> <h3>DATA-INIT</h3>
<p>This handler is called before enter in the &quot;waiting for data&quot; step. The default success reply is a 354 code telling the client to send the mail content.</p> <h3>DATA-PART</h3>
<p>This handler is called at each parts of mail content sent. It takes as argument a scalar reference to the part of data received. It is deprecated to change the contents of this scalar.</p> <h3>RSET</h3>
<p>Handler takes no argument.</p>
<p>On success, all step are initialized and sender/recipients list are flushed.</p> <h3>QUIT</h3>
<p>Handler takes no argument.</p>
<p>Connection is closed after this command. This behavior may change in future, you will probably be able to control the closing of connection.</p> <h2>SEE ALSO</h2>
<p>Please, see Net::Server::Mail, Net::Server::Mail::ESMTP and Net::Server::Mail::LMTP.</p> <h2>AUTHOR</h2>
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
