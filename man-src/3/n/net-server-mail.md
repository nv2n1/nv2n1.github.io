---
title: "Net::Server::Mail(3)"
name: "net-server-mail"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-mail/"
description: "Net::Server::Mail – Class to easily create a mail server"
---

<p>Net::Server::Mail – Class to easily create a mail server</p> <h2>SYNOPSIS</h2>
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
<p>This module is a versatile and extensible implementation of the SMTP protocol and its different evolutions like ESMTP and LMTP. The event driven object-oriented API makes easy to incorporate the SMTP protocol to your programs.</p>
<p>Other SMTPd implementations don't support useful ESMTP extensions and the LMTP protocol. Their interface design precludes adding them later. So I've decided to rewrite a complete implementation with extensibility in mind.</p>
<p>It provides mechanism to easy addition future or not yet implemented ESMTP extensions. Developers can hook code at each SMTP session state and change the module's behaviors by registering event call-backs. The class is designed to be easily inherited from.</p>
<p>This class is the base class for mail service protocols such as <b>Net::Server::Mail::SMTP</b>, <b>Net::Server::Mail::ESMTP</b> and <b>Net::Server::Mail::LMTP</b>. Refer to the documentation provided with each of these modules.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $instance = Net::Server::Mail-&gt;new( [option =&gt; 'value', ...] )
</pre>
<p>options:</p>
<dl> 
<dt>handle_in</dt> 
<dd>Sets the input handle, from which the server reads data. Defaults to STDIN.</dd> 
<dt>handle_out</dt> 
<dd>Sets the output handle, to which the server writes data. Defaults to STDOUT.</dd> 
<dt>socket</dt> 
<dd>Sets a socket to be used for server reads and writes instead of handles.</dd> 
<dt>error_sleep_time</dt> 
<dd>Number of seconds to wait for before printing an error message. This avoids some DoS attacks that attempt to flood the server with bogus commands. A value of 0 turns this feature off. Defaults to 0.</dd> 
<dt>idle_timeout</dt> 
<dd>Number of seconds a connection must remain idle before it is closed. A value of 0 turns this feature off. Defaults to 0.</dd>
</dl> <h3>dojob</h3>
<p>Some commands need to do a job after the handler call. The handler may want to override this to prevent the job from being executed.</p>
<p>By calling this method with a (defined) false value as an argument, the expected job isn't executed. Defaults to true.</p> <h3>set_callback</h3>
<pre>  ($success, $code, $msg) = $obj-&gt;set_callback(VERB, \&amp;function, $context)&gt;
</pre>
<p>Sets the callback code to be called on a particular event. The function should return 1 to 3 values: (success, [return_code, [&quot;message&quot;]]).</p>

<pre>    $mailserver-&gt;set_callback
    (
        'RCPT', sub
        {
            my($address) = @_;
            if(is_relayed($address))
            {
                # default success code/message will be used
                return 1;
            }
            else
            {
                return(0, 513, 'Relaying denied.');
            }
        }
    );
</pre> <h3>process</h3>
<pre>    $mailserver-&gt;process;
</pre>
<p>Start a new session.</p> <h3>banner</h3>
<p>Send the introduction banner. You have to call it manually when are using <b>process_once()</b> method. Don't use it with <b>process()</b> method.</p> <h2>EVENTS</h2> <h3>banner</h3>
<p>Append at the opening of a new connection.</p>
<p>Handler takes no argument.</p> <h3>timeout</h3>
<p>This event append where timeout is exceeded.</p>
<p>Handler takes no argument.</p> <h3>timeout</h3>
<p>This event append where connection is closed or an error occurs during reading from socket.</p>
<p>Takes the error description as an argument if an error occurred and the argument is undefined if the session was closed by peer.</p>

<pre>    $mailserver-&gt;set_callback
    (
        'stop_session', sub
        {
            my($session, $err) = @_;
            if( defined $err )
            {
                print &quot;Error occurred during processing: $err\n&quot;;
            }
            else
            {
                print &quot;Session closed py peer\n&quot;;
            }
            return 1;
        }
    );
</pre> <h2>SEE ALSO</h2>
<p>Please, see Net::Server::Mail::SMTP, Net::Server::Mail::ESMTP and Net::Server::Mail::LMTP.</p> <h2>AUTHOR</h2>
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
<dl> 
<dt>Copyright (C) 2002 - Olivier Poitrey</dt> 
 
<dt>Copyright (C) 2007-2013 - Xavier Guimard</dt> 

</dl> <h3>STARTTLS</h3>
<dl> 
<dt>Copyright (C) 2009 - Dan Moore &lt;dan at moore.cx&gt;</dt> 
 
<dt>Copyright (C) 2013 - Mytram &lt;rmytram@gmail.com&gt;</dt> 
 
<dt>Copyright (C) 2013 - Xavier Guimard &lt;x.guimard@free.fr&gt;</dt> 

</dl> <h3>Contributors</h3>
<dl> 
<dt>2012 - Georg Hoesch (patch to reduce memory consumption)</dt> 

</dl>
