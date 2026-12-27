---
title: "Net::POP3(3)"
name: "net-pop3"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-pop3/"
description: "Net::POP3 – Post Office Protocol 3 Client class (RFC1939)"
---

<p>Net::POP3 – Post Office Protocol 3 Client class (RFC1939)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::POP3;
    # Constructors
    $pop = Net::POP3-&gt;new('pop3host');
    $pop = Net::POP3-&gt;new('pop3host', Timeout =&gt; 60);
    $pop = Net::POP3-&gt;new('pop3host', SSL =&gt; 1, Timeout =&gt; 60);
    if ($pop-&gt;login($username, $password) &gt; 0) {
      my $msgnums = $pop-&gt;list; # hashref of msgnum =&gt; size
      foreach my $msgnum (keys %$msgnums) {
        my $msg = $pop-&gt;get($msgnum);
        print @$msg;
        $pop-&gt;delete($msgnum);
      }
    }
    $pop-&gt;quit;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a client interface to the POP3 protocol, enabling a perl5 application to talk to POP3 servers. This documentation assumes that you are familiar with the POP3 protocol described in RFC1939. With IO::Socket::SSL installed it also provides support for implicit and explicit TLS encryption, i.e. POP3S or POP3+STARTTLS.</p>
<p>A new Net::POP3 object must be created with the <i>new</i> method. Once this has been done, all POP3 commands are accessed via method calls on the object.</p>
<p>The Net::POP3 class is a subclass of Net::Cmd and (depending on avaibility) of IO::Socket::IP, IO::Socket::INET6 or IO::Socket::INET.</p> <h3>Class Methods</h3>
<dl> 
<dt>&quot;new([$host][, %options])&quot;</dt> 
<dd>This is the constructor for a new Net::POP3 object. $host is the name of the remote host to which an POP3 connection is required. <p>$host is optional. If $host is not given then it may instead be passed as the &quot;Host&quot; option described below. If neither is given then the &quot;POP3_Hosts&quot; specified in &quot;Net::Config&quot; will be used.</p> <p>%options are passed in a hash like fashion, using key and value pairs. Possible options are:</p> <p><b>Host</b> - POP3 host to connect to. It may be a single scalar, as defined for the &quot;PeerAddr&quot; option in IO::Socket::INET, or a reference to an array with hosts to try in turn. The &quot;host&quot; method will return the value which was used to connect to the host.</p> <p><b>Port</b> - port to connect to. Default - 110 for plain POP3 and 995 for POP3s (direct SSL).</p> <p><b>SSL</b> - If the connection should be done from start with SSL, contrary to later upgrade with &quot;starttls&quot;. You can use SSL arguments as documented in IO::Socket::SSL, but it will usually use the right arguments already.</p> <p><b>LocalAddr</b> and <b>LocalPort</b> - These parameters are passed directly to IO::Socket to allow binding the socket to a specific local address and port. For compatibility with older versions <b>ResvPort</b> can be used instead of <b>LocalPort</b>.</p> <p><b>Domain</b> - This parameter is passed directly to IO::Socket and makes it possible to enforce IPv4 connections even if IO::Socket::IP is used as super class. Alternatively <b>Family</b> can be used.</p> <p><b>Timeout</b> - Maximum time, in seconds, to wait for a response from the POP3 server (default: 120)</p> <p><b>Debug</b> - Enable debugging information</p> </dd>
</dl> <h3>Object Methods</h3>
<p>Unless otherwise stated all methods return either a <i>true</i> or <i>false</i> value, with <i>true</i> meaning that the operation was a success. When a method states that it returns a value, failure will be returned as <i>undef</i> or an empty list.</p>
<p>&quot;Net::POP3&quot; inherits from &quot;Net::Cmd&quot; so methods defined in &quot;Net::Cmd&quot; may be used to send commands to the remote POP3 server in addition to the methods documented here.</p>
<dl> 
<dt>host()</dt> 
<dd>Returns the value used by the constructor, and passed to IO::Socket::INET, to connect to the host.</dd> 
<dt>&quot;auth($username, $password)&quot;</dt> 
<dd>Attempt SASL authentication.</dd> 
<dt>user($user)</dt> 
<dd>Send the USER command.</dd> 
<dt>pass($pass)</dt> 
<dd>Send the PASS command. Returns the number of messages in the mailbox.</dd> 
<dt>&quot;login([$user[, $pass]])&quot;</dt> 
<dd>Send both the USER and PASS commands. If $pass is not given the &quot;Net::POP3&quot; uses &quot;Net::Netrc&quot; to lookup the password using the host and username. If the username is not specified then the current user name will be used. <p>Returns the number of messages in the mailbox. However if there are no messages on the server the string &quot;0E0&quot; will be returned. This is will give a true value in a boolean context, but zero in a numeric context.</p> <p>If there was an error authenticating the user then <i>undef</i> will be returned.</p> </dd> 
<dt>starttls(%sslargs)</dt> 
<dd>Upgrade existing plain connection to SSL. You can use SSL arguments as documented in IO::Socket::SSL, but it will usually use the right arguments already.</dd> 
<dt>&quot;apop([$user[, $pass]])&quot;</dt> 
<dd>Authenticate with the server identifying as $user with password $pass. Similar to &quot;login&quot;, but the password is not sent in clear text. <p>To use this method you must have the Digest::MD5 or the MD5 module installed, otherwise this method will return <i>undef</i>.</p> </dd> 
<dt>banner()</dt> 
<dd>Return the sever's connection banner</dd> 
<dt>capa()</dt> 
<dd>Return a reference to a hash of the capabilities of the server. APOP is added as a pseudo capability. Note that I've been unable to find a list of the standard capability values, and some appear to be multi-word and some are not. We make an attempt at intelligently parsing them, but it may not be correct.</dd> 
<dt>capabilities()</dt> 
<dd>Just like capa, but only uses a cache from the last time we asked the server, so as to avoid asking more than once.</dd> 
<dt>&quot;top($msgnum[, $numlines])&quot;</dt> 
<dd>Get the header and the first $numlines of the body for the message $msgnum. Returns a reference to an array which contains the lines of text read from the server.</dd> 
<dt>list([$msgnum])</dt> 
<dd>If called with an argument the &quot;list&quot; returns the size of the message in octets. <p>If called without arguments a reference to a hash is returned. The keys will be the $msgnum's of all undeleted messages and the values will be their size in octets.</p> </dd> 
<dt>&quot;get($msgnum[, $fh])&quot;</dt> 
<dd>Get the message $msgnum from the remote mailbox. If $fh is not given then get returns a reference to an array which contains the lines of text read from the server. If $fh is given then the lines returned from the server are printed to the filehandle $fh.</dd> 
<dt>getfh($msgnum)</dt> 
<dd>As per <b>get()</b>, but returns a tied filehandle. Reading from this filehandle returns the requested message. The filehandle will return EOF at the end of the message and should not be reused.</dd> 
<dt>last()</dt> 
<dd>Returns the highest $msgnum of all the messages accessed.</dd> 
<dt>popstat()</dt> 
<dd>Returns a list of two elements. These are the number of undeleted elements and the size of the mbox in octets.</dd> 
<dt>ping($user)</dt> 
<dd>Returns a list of two elements. These are the number of new messages and the total number of messages for $user.</dd> 
<dt>uidl([$msgnum])</dt> 
<dd>Returns a unique identifier for $msgnum if given. If $msgnum is not given &quot;uidl&quot; returns a reference to a hash where the keys are the message numbers and the values are the unique identifiers.</dd> 
<dt>delete($msgnum)</dt> 
<dd>Mark message $msgnum to be deleted from the remote mailbox. All messages that are marked to be deleted will be removed from the remote mailbox when the server connection closed.</dd> 
<dt>reset()</dt> 
<dd>Reset the status of the remote POP3 server. This includes resetting the status of all messages to not be deleted.</dd> 
<dt>quit()</dt> 
<dd>Quit and close the connection to the remote POP3 server. Any messages marked as deleted will be deleted from the remote mailbox.</dd> 
<dt>can_inet6()</dt> 
<dd>Returns whether we can use IPv6.</dd> 
<dt>can_ssl()</dt> 
<dd>Returns whether we can use SSL.</dd>
</dl> <h3>Notes</h3>
<p>If a &quot;Net::POP3&quot; object goes out of scope before &quot;quit&quot; method is called then the &quot;reset&quot; method will called before the connection is closed. This means that any messages marked to be deleted will not be.</p> <h2>EXPORTS</h2>
<p><i>None</i>.</p> <h2>KNOWN BUGS</h2>
<p>See &lt;https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=libnet&gt;.</p> <h2>SEE ALSO</h2>
<p>Net::Netrc, Net::Cmd, IO::Socket::SSL.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com &lt;mailto:gbarr@pobox.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining libnet as of version 1.22_02.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-2004 Graham Barr. All rights reserved.</p>
<p>Copyright (C) 2013-2016, 2020 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 3.15</p> <h2>DATE</h2>
<p>20 March 2023</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
