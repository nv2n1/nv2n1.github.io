---
title: "Socket::MsgHdr(3)"
name: "socket-msghdr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socket-msghdr/"
description: "Socket::MsgHdr – sendmsg, recvmsg and ancillary data operations"
---

<p>Socket::MsgHdr – sendmsg, recvmsg and ancillary data operations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Socket::MsgHdr;
  use Socket;
  # sendto() behavior
  my $echo = sockaddr_in(7, inet_aton("10.20.30.40"));
  my $outMsg = new Socket::MsgHdr(buf  =&gt; "Testing echo service",
                                  name =&gt; $echo);
  sendmsg(OUT, $outMsg, 0) or die "sendmsg: $!\n";
  # recvfrom() behavior, OO-style
  my $msgHdr = new Socket::MsgHdr(buflen =&gt; 512)
  $msgHdr-&gt;buflen(8192);    # maybe 512 wasn't enough!
  $msgHdr-&gt;namelen(256);    # only 16 bytes needed for IPv4
  die "recvmsg: $!\n" unless defined recvmsg(IN, $msgHdr, 0);
  my ($port, $iaddr) = sockaddr_in($msgHdr-&gt;name());
  my $dotted = inet_ntoa($iaddr);
  print "$dotted:$port said: " . $msgHdr-&gt;buf() . "\n";
  # Pack ancillary data for sending
  $outHdr-&gt;cmsghdr(SOL_SOCKET,                # cmsg_level
                   SCM_RIGHTS,                # cmsg_type
                   pack("i", fileno(STDIN))); # cmsg_data
  sendmsg(OUT, $outHdr);
  # Unpack the same
  my $inHdr = Socket::MsgHdr-&gt;new(buflen =&gt; 8192, controllen =&gt; 256);
  recvmsg(IN, $inHdr, $flags);
  my ($level, $type, $data) = $inHdr-&gt;cmsghdr();
  my $new_fileno = unpack('i', $data);
  open(NewFH, '&lt;&amp;=' . $new_fileno);     # voila!</code></pre><h2>DESCRIPTION</h2>
<p>Socket::MsgHdr provides advanced socket messaging operations via sendmsg and recvmsg. Like their C counterparts, these functions accept few parameters, instead stuffing a lot of information into a complex structure.</p>
<p>This structure describes the message sent or received (buf), the peer on the other end of the socket (name), and ancillary or so-called control information (cmsghdr). This ancillary data may be used for file descriptor passing, IPv6 operations, and a host of implemenation-specific extensions.</p> <h3>FUNCTIONS</h3>
<dl> 
<dt>sendmsg SOCKET, MSGHDR</dt> 
 
<dt>sendmsg SOCKET, MSGHDR, FLAGS</dt> 
<dd>Send a message as described by &quot;Socket::MsgHdr&quot; MSGHDR over SOCKET, optionally as specified by FLAGS (default 0). MSGHDR should supply at least a <i>buf</i> member, and connectionless socket senders might also supply a <i>name</i> member. Ancillary data may be sent via <i>control</i>. <p>Returns number of bytes sent, or undef on failure.</p> </dd> 
<dt>recvmsg SOCKET, MSGHDR</dt> 
 
<dt>recvmsg SOCKET, MSGHDR, FLAGS</dt> 
<dd>Receive a message as requested by &quot;Socket::MsgHdr&quot; MSGHDR from SOCKET, optionally as specified by FLAGS (default 0). The caller requests <i>buflen</i> bytes in MSGHDR, possibly also recording up to <i>namelen</i> bytes of the sender's (packed) address and perhaps <i>controllen</i> bytes of ancillary data. <p>Returns number of bytes received, or undef on failure. <i>buflen</i> et. al. are updated to reflect the actual lengths of received data.</p> </dd>
</dl> <h3>Socket::MsgHdr</h3>
<dl> 
<dt>new [PARAMETERS]</dt> 
<dd>Return a new Socket::MsgHdr object. Optional PARAMETERS may specify method names (&quot;buf&quot;, &quot;name&quot;, &quot;control&quot;, &quot;flags&quot; or their corresponding <i>...len</i> methods where applicable) and values, sparing an explicit call to those methods.</dd> 
<dt>buf [SCALAR]</dt> 
 
<dt>buflen LENGTH</dt> 
<dd>&quot;buf&quot; gets the current message buffer or sets it to SCALAR. &quot;buflen&quot; allocates LENGTH bytes for use in recvmsg.</dd> 
<dt>name [SCALAR]</dt> 
 
<dt>namelen LENGTH</dt> 
<dd>Get or set the socket name (address) buffer, an attribute analogous to the optional TO and FROM parameters of &quot;send&quot; in perlfunc and &quot;recv&quot; in perlfunc. Note that socket names are packed structures.</dd> 
<dt>controllen LENGTH</dt> 
<dd>Prepare the ancillary data buffer to receive LENGTH bytes. There is a corresponding &quot;control&quot; method, but its use is discouraged -- you have to &quot;pack&quot; in perlfunc the &quot;struct cmsghdr&quot; yourself. Instead see cmsghdr below for convenient access to the control member.</dd> 
<dt>flags [FLAGS]</dt> 
<dd>Get or set the Socket::MsgHdr flags, distinct from the sendmsg or recvmsg flags. Example:  <pre>  $hdr = new Socket::MsgHdr (buflen =&gt; 512, controllen =&gt; 3);
  recvmsg(IN, $hdr);
  if ($hdr-&gt;flags &amp; MSG_CTRUNC) {   # &amp;Socket::MSG_CTRUNC
    warn &quot;Yikes!  Ancillary data was truncated\n&quot;;
  }
    </pre> </dd> 
<dt>cmsghdr</dt> 
 
<dt>cmsghdr LEVEL, TYPE, DATA [ LEVEL, TYPE, DATA ... ]</dt> 
<dd>Without arguments, this method returns a list of &quot;LEVEL, TYPE, DATA, ...&quot;, or an empty list if there is no ancillary data. With arguments, this method copies and flattens its parameters into the internal control buffer. <p>In any case, DATA is in a message-specific format which likely requires special treatment (packing or unpacking).</p> <p>Examples:</p>  <pre>   my @cmsg = $hdr-&gt;cmsghdr();
   while (my ($level, $type, $data) = splice(@cmsg, 0, 3)) {
     warn &quot;unknown cmsg LEVEL\n&quot;, next unless $level == IPPROTO_IPV6;
     warn &quot;unknown cmsg TYPE\n&quot;, next unless $type == IPV6_PKTINFO;
     ...
   }
   my $data = pack(&quot;i&quot; x @filehandles, map {fileno $_} @filehandles);
   my $hdr-&gt;cmsghdr(SOL_SOCKET, SCM_RIGHTS, $data);
   sendmsg(S, $hdr);
    </pre> </dd>
</dl> <h3>EXPORT</h3>
<p>&quot;Socket::MsgHdr&quot; exports sendmsg and recvmsg by default into the caller's namespace, and in any case these methods into the IO::Socket namespace.</p> <h2>BUGS</h2>
<p>The underlying XS presently makes use of RFC 2292 CMSG_* manipulation macros, which may not be available on all systems supporting sendmsg/recvmsg as known to 4.3BSD Reno/POSIX.1g. Older &quot;struct msghdr&quot; definitions with &quot;msg_accrights&quot; members (instead of &quot;msg_control&quot;) are not supported at all.</p>
<p>There is no Socket::CMsgHdr, which may be a good thing. Examples are meager, see the t/ directory for send(to) and recv(from) emulations in terms of this module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2), <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), File::FDpasser, RFC 2292 &lt;https://tools.ietf.org/html/rfc2292&gt;</p> <h2>AUTHOR</h2>
<p>Michael J. Pomraning, co-maintained by Felipe Gasper</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003, 2010 by Michael J. Pomraning</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
