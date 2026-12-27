---
title: "Net::SMTP(3)"
name: "net-smtp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-smtp/"
description: "Net::SMTP – Simple Mail Transfer Protocol Client"
---

<p>Net::SMTP – Simple Mail Transfer Protocol Client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SMTP;
    # Constructors
    $smtp = Net::SMTP-&gt;new('mailhost');
    $smtp = Net::SMTP-&gt;new('mailhost', Timeout =&gt; 60);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a client interface to the SMTP and ESMTP protocol, enabling a perl5 application to talk to SMTP servers. This documentation assumes that you are familiar with the concepts of the SMTP protocol described in RFC2821. With IO::Socket::SSL installed it also provides support for implicit and explicit TLS encryption, i.e. SMTPS or SMTP+STARTTLS.</p>
<p>The Net::SMTP class is a subclass of Net::Cmd and (depending on avaibility) of IO::Socket::IP, IO::Socket::INET6 or IO::Socket::INET.</p> <h3>Class Methods</h3>
<dl> 
<dt>&quot;new([$host][, %options])&quot;</dt> 
<dd>This is the constructor for a new Net::SMTP object. $host is the name of the remote host to which an SMTP connection is required. <p>On failure &quot;undef&quot; will be returned and $@ will contain the reason for the failure.</p> <p>$host is optional. If $host is not given then it may instead be passed as the &quot;Host&quot; option described below. If neither is given then the &quot;SMTP_Hosts&quot; specified in &quot;Net::Config&quot; will be used.</p> <p>%options are passed in a hash like fashion, using key and value pairs. Possible options are:</p> <p><b>Hello</b> - SMTP requires that you identify yourself. This option specifies a string to pass as your mail domain. If not given localhost.localdomain will be used.</p> <p><b>SendHello</b> - If false then the EHLO (or HELO) command that is normally sent when constructing the object will not be sent. In that case the command will have to be sent manually by calling hello() instead.</p> <p><b>Host</b> - SMTP host to connect to. It may be a single scalar (hostname[:port]), as defined for the &quot;PeerAddr&quot; option in IO::Socket::INET, or a reference to an array with hosts to try in turn. The &quot;host&quot; method will return the value which was used to connect to the host. Format - &quot;PeerHost&quot; from IO::Socket::INET new method.</p> <p><b>Port</b> - port to connect to. Default - 25 for plain SMTP and 465 for immediate SSL.</p> <p><b>SSL</b> - If the connection should be done from start with SSL, contrary to later upgrade with &quot;starttls&quot;. You can use SSL arguments as documented in IO::Socket::SSL, but it will usually use the right arguments already.</p> <p><b>LocalAddr</b> and <b>LocalPort</b> - These parameters are passed directly to IO::Socket to allow binding the socket to a specific local address and port.</p> <p><b>Domain</b> - This parameter is passed directly to IO::Socket and makes it possible to enforce IPv4 connections even if IO::Socket::IP is used as super class. Alternatively <b>Family</b> can be used.</p> <p><b>Timeout</b> - Maximum time, in seconds, to wait for a response from the SMTP server (default: 120)</p> <p><b>ExactAddresses</b> - If true then all $address arguments must be as defined by &quot;addr-spec&quot; in RFC2822. If not given, or false, then Net::SMTP will attempt to extract the address from the value passed.</p> <p><b>Debug</b> - Enable debugging information</p> <p>Example:</p>  <pre>    $smtp = Net::SMTP-&gt;new('mailhost',
                           Hello =&gt; 'my.mail.domain',
                           Timeout =&gt; 30,
                           Debug   =&gt; 1,
                          );
    # the same
    $smtp = Net::SMTP-&gt;new(
                           Host =&gt; 'mailhost',
                           Hello =&gt; 'my.mail.domain',
                           Timeout =&gt; 30,
                           Debug   =&gt; 1,
                          );
    # the same with direct SSL
    $smtp = Net::SMTP-&gt;new('mailhost',
                           Hello =&gt; 'my.mail.domain',
                           Timeout =&gt; 30,
                           Debug   =&gt; 1,
                           SSL     =&gt; 1,
                          );
    # Connect to the default server from Net::config
    $smtp = Net::SMTP-&gt;new(
                           Hello =&gt; 'my.mail.domain',
                           Timeout =&gt; 30,
                          );
    </pre> </dd>
</dl> <h2>Object Methods</h2>
<p>Unless otherwise stated all methods return either a <i>true</i> or <i>false</i> value, with <i>true</i> meaning that the operation was a success. When a method states that it returns a value, failure will be returned as <i>undef</i> or an empty list.</p>
<p>&quot;Net::SMTP&quot; inherits from &quot;Net::Cmd&quot; so methods defined in &quot;Net::Cmd&quot; may be used to send commands to the remote SMTP server in addition to the methods documented here.</p>
<dl> 
<dt>banner()</dt> 
<dd>Returns the banner message which the server replied with when the initial connection was made.</dd> 
<dt>domain()</dt> 
<dd>Returns the domain that the remote SMTP server identified itself as during connection.</dd> 
<dt>hello($domain)</dt> 
<dd>Tell the remote server the mail domain which you are in using the EHLO command (or HELO if EHLO fails). Since this method is invoked automatically when the Net::SMTP object is constructed the user should normally not have to call it manually.</dd> 
<dt>host()</dt> 
<dd>Returns the value used by the constructor, and passed to IO::Socket::INET, to connect to the host.</dd> 
<dt>etrn($domain)</dt> 
<dd>Request a queue run for the $domain given.</dd> 
<dt>starttls(%sslargs)</dt> 
<dd>Upgrade existing plain connection to SSL. You can use SSL arguments as documented in IO::Socket::SSL, but it will usually use the right arguments already.</dd> 
<dt>&quot;auth($username, $password)&quot;</dt> 
 
<dt>auth($sasl)</dt> 
<dd>Attempt SASL authentication. Requires Authen::SASL module. The first form constructs a new Authen::SASL object using the given username and password; the second form uses the given Authen::SASL object.</dd> 
<dt>&quot;mail($address[, %options])&quot;</dt> 
 
<dt>send($address)</dt> 
 
<dt>send_or_mail($address)</dt> 
 
<dt>send_and_mail($address)</dt> 
<dd>Send the appropriate command to the server MAIL, SEND, SOML or SAML. $address is the address of the sender. This initiates the sending of a message. The method &quot;recipient&quot; should be called for each address that the message is to be sent to. <p>The &quot;mail&quot; method can take some additional ESMTP %options which is passed in hash like fashion, using key and value pairs. Possible options are:</p>  <pre> Size        =&gt; &lt;bytes&gt;
 Return      =&gt; &quot;FULL&quot; | &quot;HDRS&quot;
 Bits        =&gt; &quot;7&quot; | &quot;8&quot; | &quot;binary&quot;
 Transaction =&gt; &lt;ADDRESS&gt;
 Envelope    =&gt; &lt;ENVID&gt;     # xtext-encodes its argument
 ENVID       =&gt; &lt;ENVID&gt;     # similar to Envelope, but expects argument encoded
 XVERP       =&gt; 1
 AUTH        =&gt; &lt;submitter&gt; # encoded address according to RFC 2554
    </pre> <p>The &quot;Return&quot; and &quot;Envelope&quot; parameters are used for DSN (Delivery Status Notification).</p> <p>The submitter address in &quot;AUTH&quot; option is expected to be in a format as required by RFC 2554, in an RFC2821-quoted form and xtext-encoded, or &lt;&gt; .</p> </dd> 
<dt>reset()</dt> 
<dd>Reset the status of the server. This may be called after a message has been initiated, but before any data has been sent, to cancel the sending of the message.</dd> 
<dt>&quot;recipient($address[, $address[, ...]][, %options])&quot;</dt> 
<dd>Notify the server that the current message should be sent to all of the addresses given. Each address is sent as a separate command to the server. Should the sending of any address result in a failure then the process is aborted and a <i>false</i> value is returned. It is up to the user to call &quot;reset&quot; if they so desire. <p>The &quot;recipient&quot; method can also pass additional case-sensitive %options as an anonymous hash using key and value pairs. Possible options are:</p>  <pre>  Notify  =&gt; ['NEVER'] or ['SUCCESS','FAILURE','DELAY']  (see below)
  ORcpt   =&gt; &lt;ORCPT&gt;
  SkipBad =&gt; 1        (to ignore bad addresses)
    </pre> <p>If &quot;SkipBad&quot; is true the &quot;recipient&quot; will not return an error when a bad address is encountered and it will return an array of addresses that did succeed.</p>  <pre>  $smtp-&gt;recipient($recipient1,$recipient2);  # Good
  $smtp-&gt;recipient($recipient1,$recipient2, { SkipBad =&gt; 1 });  # Good
  $smtp-&gt;recipient($recipient1,$recipient2, { Notify =&gt; ['FAILURE','DELAY'], SkipBad =&gt; 1 });  # Good
  @goodrecips=$smtp-&gt;recipient(@recipients, { Notify =&gt; ['FAILURE'], SkipBad =&gt; 1 });  # Good
  $smtp-&gt;recipient(&quot;$recipient,$recipient2&quot;); # BAD
    </pre> <p>Notify is used to request Delivery Status Notifications (DSNs), but your SMTP/ESMTP service may not respect this request depending upon its version and your site's SMTP configuration.</p> <p>Leaving out the Notify option usually defaults an SMTP service to its default behavior equivalent to ['FAILURE'] notifications only, but again this may be dependent upon your site's SMTP configuration.</p> <p>The NEVER keyword must appear by itself if used within the Notify option and &quot;requests that a DSN not be returned to the sender under any conditions.&quot;</p>  <pre>  {Notify =&gt; ['NEVER']}
  $smtp-&gt;recipient(@recipients, { Notify =&gt; ['NEVER'], SkipBad =&gt; 1 });  # Good
    </pre> <p>You may use any combination of these three values 'SUCCESS','FAILURE','DELAY' in the anonymous array reference as defined by RFC3461 (see &lt;https://www.ietf.org/rfc/rfc3461.txt&gt; for more information. Note: quotations in this topic from same.).</p> <p>A Notify parameter of 'SUCCESS' or 'FAILURE' &quot;requests that a DSN be issued on successful delivery or delivery failure, respectively.&quot;</p> <p>A Notify parameter of 'DELAY' &quot;indicates the sender's willingness to receive delayed DSNs. Delayed DSNs may be issued if delivery of a message has been delayed for an unusual amount of time (as determined by the Message Transfer Agent (MTA) at which the message is delayed), but the final delivery status (whether successful or failure) cannot be determined. The absence of the DELAY keyword in a NOTIFY parameter requests that a &quot;delayed&quot; DSN NOT be issued under any conditions.&quot;</p>  <pre>  {Notify =&gt; ['SUCCESS','FAILURE','DELAY']}
  $smtp-&gt;recipient(@recipients, { Notify =&gt; ['FAILURE','DELAY'], SkipBad =&gt; 1 });  # Good
    </pre> <p>ORcpt is also part of the SMTP DSN extension according to RFC3461. It is used to pass along the original recipient that the mail was first sent to. The machine that generates a DSN will use this address to inform the sender, because he can't know if recipients get rewritten by mail servers. It is expected to be in a format as required by RFC3461, xtext-encoded.</p> </dd> 
<dt>&quot;to($address[, $address[, ...]])&quot;</dt> 
 
<dt>&quot;cc($address[, $address[, ...]])&quot;</dt> 
 
<dt>&quot;bcc($address[, $address[, ...]])&quot;</dt> 
<dd>Synonyms for &quot;recipient&quot;.</dd> 
<dt>data([$data])</dt> 
<dd>Initiate the sending of the data from the current message. <p>$data may be a reference to a list or a list and must be encoded by the caller to octets of whatever encoding is required, e.g. by using the Encode module's encode() function.</p> <p>If specified the contents of $data and a termination string &quot;.\r\n&quot; is sent to the server. The result will be true if the data was accepted.</p> <p>If $data is not specified then the result will indicate that the server wishes the data to be sent. The data must then be sent using the &quot;datasend&quot; and &quot;dataend&quot; methods described in Net::Cmd.</p> </dd> 
<dt>bdat($data)</dt> 
 
<dt>bdatlast($data)</dt> 
<dd>Use the alternate $data command &quot;BDAT&quot; of the data chunking service extension defined in RFC1830 for efficiently sending large MIME messages.</dd> 
<dt>expand($address)</dt> 
<dd>Request the server to expand the given address Returns an array which contains the text read from the server.</dd> 
<dt>verify($address)</dt> 
<dd>Verify that $address is a legitimate mailing address. <p>Most sites usually disable this feature in their SMTP service configuration. Use &quot;Debug =&gt; 1&quot; option under <b>new()</b> to see if disabled.</p> </dd> 
<dt>help([$subject])</dt> 
<dd>Request help text from the server. Returns the text or undef upon failure</dd> 
<dt>quit()</dt> 
<dd>Send the QUIT command to the remote SMTP server and close the socket connection.</dd> 
<dt>can_inet6()</dt> 
<dd>Returns whether we can use IPv6.</dd> 
<dt>can_ssl()</dt> 
<dd>Returns whether we can use SSL.</dd>
</dl> <h3>Addresses</h3>
<p>Net::SMTP attempts to DWIM with addresses that are passed. For example an application might extract The From: line from an email and pass that to <b>mail()</b>. While this may work, it is not recommended. The application should really use a module like Mail::Address to extract the mail address and pass that.</p>
<p>If &quot;ExactAddresses&quot; is passed to the constructor, then addresses should be a valid rfc2821-quoted address, although Net::SMTP will accept the address surrounded by angle brackets.</p>

<pre> funny user@domain      WRONG
 &quot;funny user&quot;@domain    RIGHT, recommended
 &lt;&quot;funny user&quot;@domain&gt;  OK
</pre> <h2>EXAMPLES</h2>
<p>This example prints the mail domain name of the SMTP server known as mailhost:</p>

<pre>    #!/usr/local/bin/perl -w
    use Net::SMTP;
    $smtp = Net::SMTP-&gt;new('mailhost');
    print $smtp-&gt;domain,&quot;\n&quot;;
    $smtp-&gt;quit;
</pre>
<p>This example sends a small message to the postmaster at the SMTP server known as mailhost:</p>

<pre>    #!/usr/local/bin/perl -w
    use Net::SMTP;
    my $smtp = Net::SMTP-&gt;new('mailhost');
    $smtp-&gt;mail($ENV{USER});
    if ($smtp-&gt;to('postmaster')) {
     $smtp-&gt;data();
     $smtp-&gt;datasend(&quot;To: postmaster\n&quot;);
     $smtp-&gt;datasend(&quot;\n&quot;);
     $smtp-&gt;datasend(&quot;A simple test message\n&quot;);
     $smtp-&gt;dataend();
    } else {
     print &quot;Error: &quot;, $smtp-&gt;message();
    }
    $smtp-&gt;quit;
</pre> <h2>EXPORTS</h2>
<p><i>None</i>.</p> <h2>KNOWN BUGS</h2>
<p>See &lt;https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=libnet&gt;.</p> <h2>SEE ALSO</h2>
<p>Net::Cmd, IO::Socket::SSL.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com &lt;mailto:gbarr@pobox.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining libnet as of version 1.22_02.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-2004 Graham Barr. All rights reserved.</p>
<p>Copyright (C) 2013-2016, 2020 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 3.15</p> <h2>DATE</h2>
<p>20 March 2023</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
