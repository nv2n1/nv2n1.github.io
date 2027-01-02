---
title: "NetSDS::App::SMTPD(3)"
name: "netsds-app-smtpd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-app-smtpd/"
description: "NetSDS::App::SMTPD"
---

<p>NetSDS::App::SMTPD</p> <h2>SYNOPSIS</h2>
<pre><code>use NetSDS::App::SMTPD</code></pre> <h2>NetSDS::App::SMTPD::Socket</h2>
<p>Needs for work with socket. This module is a parent for NetSDS::App::SMTPD and NetSDS::App::SMTPD::Client and a child of a NetSDS::APP</p>
<p><i>ITEMS</i></p>
<dl> 
<dt><b>create_socket</b></dt> 
<dd>Creating a simple socket which could be transformed into a listening in NetSDS::App::SMTPD and could be used in NetSDS::App::SMTPD::Client for accept connection</dd> 
<dt><b>can_read</b></dt> 
<dd>This method uses for making a timeout before connections to the server: if there is no connections to accept, program would be just waiting in select while the connection appeared.</dd> 
<dt><b>close_socket</b></dt> 
<dd>Close socket</dd>
</dl> <h2>NetSDS::App::SMTPD::Client</h2>
<p>Provides the smtp protocol bu using Net::Server::Mail::SMTP. Had attributes: smtp - an object of Net::Server::Mail::SMTP, ip - ip of the remote host, headers - ref hash with headers of a message, msg - a body of a message.</p>
<p><i>ITEMS</i></p>
<dl> 
<dt><b>set_callback</b> and <b>process</b></dt> 
<dd>All that subs do - its only call the methods of a Net::Server::Mail::SMTP with the same name.</dd> 
<dt><b>get_mail</b></dt> 
<dd>In this sub we parse message and set headers of the object and message body. This sub is call as a callback on event DATA</dd> 
<dt><b>get_header</b> and <b>get_msg</b></dt> 
<dd>Get methods that make you access to a header of a msg and message body. Example: $client-&gt;get_header('FROM') or $client-&gt;get_header('to');</dd>
</dl> <h2>NetSDS::App::SMTPD</h2>
<p>This module init a smtp-server.</p>
<p><i>ITEMS</i></p>
<dl> 
<dt><b>create_socket</b></dt> 
<dd>Init a listening socket by creating a simple socket Super::create_socket and make it listening.</dd> 
<dt><b>data</b></dt> 
<dd>Takes - a message that has been received, parses them and prepare the structure of headers, body for next actions</dd> 
<dt><b>accept</b></dt> 
<dd>Waiting for an smtp connection and that accept it.</dd> 
<dt><b>data</b></dt> 
 
<dt><b>process</b></dt> 

</dl> <h2>Example</h2>
<pre>        #!/usr/bin/env perl
        use strict;
        use warnings;
        Receiver-&gt;run(
                infinite  =&gt; 1,
                debug     =&gt; 1,
                verbose   =&gt; 1,
                conf_file =&gt; '../conf/mts-receiver.conf',
        );
        1;
        package Receiver;
        use base 'NetSDS::App::SMTPD';
                                    
        sub process {
                my $self = shift;
                my $client = $self-&gt;SUPER::process;
                #do something with msg;
                my $from = $client-&gt;get_header('from');
                my $msg = $client-&gt;get_msg;
                .....
                return $self;
        };
</pre>
<p>or you could reinit process like this:</p>

<pre>        sub process {
                my $self = shift;
                my $client = $self-&gt;accept;
                return unless $client;
                $client-&gt;process;
        
                #do something
                ......
                $client-&gt;close;
                return $self;
        };
</pre> <h2>AUTHOR</h2>
<p>Yana Kornienko &lt;yana@netstyle.com.ua&gt;</p>
