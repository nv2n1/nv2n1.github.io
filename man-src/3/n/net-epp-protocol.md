---
title: "Net::EPP::Protocol(3)"
name: "net-epp-protocol"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-protocol/"
description: "Net::EPP::Protocol – Low-level functions useful for both EPP clients and servers."
---

<p>Net::EPP::Protocol – Low-level functions useful for both EPP clients and servers.</p> <h2>SYNOPSIS</h2>
<pre><code>        #!/usr/bin/perl
        use Net::EPP::Protocol;
        use strict;
        # send a frame down a socket:
        Net::EPP::Protocol-&gt;send_frame($socket, $xml);
        # get a frame from a socket:
        my $xml = Net::EPP::Protocol-&gt;get_frame($socket);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements functions that are common to both EPP clients and servers that implement the TCP/TLS transport of the Extensible Provisioning Protocol (EPP) &lt;https://www.rfc-editor.org/info/std69&gt; as defined in RFC 5734 &lt;https://www.rfc-editor.org/rfc/rfc5734.html&gt;. The only user of this module is Net::EPP::Client, but it may be useful if you want to write an EPP server.</p> <h2>VARIABLES</h2> <h3>$Net::EPP::Protocol::THRESHOLD</h3>
<p>At least one EPP server implementation sends an unframed plain text error message when a client connects from an unauthorised address. As a result, when the first four bytes of the message are unpacked, the client tries to read and allocate a very large amount of memory.</p>
<p>If the apparent frame length received from a server exceeds the value of $Net::EPP::Protocol::THRESHOLD, the get_frame() method will croak.</p>
<p>The default value is 1GB.</p> <h2>METHODS</h2>
<pre>        my $xml = Net::EPP::Protocol-&gt;get_frame($socket);
</pre>
<p>This method reads a frame from the socket and returns a scalar containing the XML. $socket must be an IO::Handle or one of its subclasses (ie &quot;IO::Socket::*&quot;).</p>
<p>If the transmission fails for whatever reason, this method will croak(), so be sure to enclose it in an eval().</p>

<pre>        Net::EPP::Protocol-&gt;send_frame($socket, $xml);
</pre>
<p>This method prepares an RFC 5734 compliant EPP frame and transmits it to the remote peer. $socket must be an IO::Handle or one of its subclasses (ie &quot;IO::Socket::*&quot;).</p>
<p>If the transmission fails for whatever reason, this method will croak(), so be sure to enclose it in an eval(). Otherwise, it will return a true value.</p>

<pre>        my $frame = Net::EPP::Protocol-&gt;prep_frame($xml);
</pre>
<p>This method returns the XML frame in &quot;wire format&quot; with the protocol header prepended to it. The return value can be printed directly to an open socket, for example:</p>

<pre>        print STDOUT Net::EPP::Protocol-&gt;prep_frame($frame-&gt;toString);
</pre> <h2>COPYRIGHT</h2>
<p>This module is (c) 2008 - 2023 CentralNic Ltd and 2024 Gavin Brown. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
