---
title: "ping_iterator_get_info(3)"
name: "ping_iterator_get_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ping_iterator_get_info/"
description: "ping_iterator_get_info – Receive information about a host"
---

<p>ping_iterator_get_info – Receive information about a host</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;oping.h&gt;
  int ping_iterator_get_info (pingobj_iter_t *iter,
                  int info,
                  void *buffer,
                  size_t *buffer_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ping_iterator_get_info</b> method can be used on an host iterator to return various information about the current host.</p>
<p>The <i>iter</i> argument is an iterator as returned by <b>ping_iterator_get</b>(3) or <b>ping_iterator_next</b>(3).</p>
<p>The <i>info</i> argument specifies the type of information returned. Use the following defines:</p>
<dl> 
<dt><b>PING_INFO_USERNAME</b></dt> 
<dd>Return the hostname of the host the iterator points to as supplied by the user. This is the name you passed to <b>ping_host_add</b>(3) and which you need to pass to &quot;ping_host_remove&quot;, too.</dd> 
<dt><b>PING_INFO_HOSTNAME</b></dt> 
<dd>Return the hostname of the host the iterator points to. Since the name is looked up using the socket address this may differ from the hostname passed to <b>ping_host_add</b>(3). The hostname is actually looked up every time you call this method, no cache is involved within <i>liboping</i>. <p>It is recommended to include &quot;netdb.h&quot; and allocate <b>NI_MAXHOST</b> bytes of buffer.</p> </dd> 
<dt><b>PING_INFO_ADDRESS</b></dt> 
<dd>Return the address used in ASCII (i.e. human readable) format. The address is looked up every time you call this method. 40 bytes should be sufficient for the buffer (16 octets in hex format, seven colons and one null byte), but more won't hurt.</dd> 
<dt><b>PING_INFO_FAMILY</b></dt> 
<dd>Returns the address family of the host. The buffer should be big enough to hold an integer. The value is either <b>AF_INET</b> or <b>AF_INET6</b>.</dd> 
<dt><b>PING_INFO_LATENCY</b></dt> 
<dd>Return the last measured latency or less than zero if the timeout occurred before a echo response was received. The buffer should be big enough to hold a double value.</dd> 
<dt><b>PING_INFO_DROPPED</b></dt> 
<dd>Return the number of times that no response was received within the timeout. This value is only increased but may wrap around at the 32 bit boundary. The buffer should be big enough to hold a 32 bit integer, e. g. an &quot;uint32_t&quot;.</dd> 
<dt><b>PING_INFO_SEQUENCE</b></dt> 
<dd>Return the last sequence number sent. This number is increased regardless of echo responses being received or not. The buffer should hold an integer.</dd> 
<dt><b>PING_INFO_IDENT</b></dt> 
<dd>Return the ident that is put into every ICMP packet sent to this host. Per convention this usually is the PID of the sending process, but since <i>liboping</i> can handle several hosts in parallel it uses a (pseudo-)random number here. The buffer should be big enough to hold an integer value.</dd> 
<dt><b>PING_INFO_RECV_TTL</b></dt> 
<dd>Returns the <i>time to live</i> (TTL) of the received network packets. This number depends on the value that was used by the remote host when it sent the echo reply and has nothing to do with the <b>PING_OPT_TTL</b> of <b>ping_setopt</b>(3). The buffer should be big enough to hold an integer value.</dd> 
<dt><b>PING_INFO_RECV_QOS</b></dt> 
<dd>Returns the value of the <i>Quality of Service</i> (QoS) byte of the incoming IPv4 or IPv6 packet. This byte is not interpreted by <i>liboping</i> at all and may be DSCP / ECN or precedence / ToS depending on your network setup. Please see the appropriate RFCs for further information on values you can expect to receive. The buffer is expected to an &quot;uint8_t&quot;.</dd>
</dl>
<p>The <i>buffer</i> argument is a pointer to an appropriately sized area of memory where the result of the call will be stored. The <i>buffer_len</i> value is used as input and output: When calling <b>ping_iterator_get_info</b> it reports the size of the memory region pointed to by <i>buffer</i>. The method will write the number of bytes actually written to the memory into <i>buffer_len</i> before returning.</p> <h2>RETURN VALUE</h2>
<p><b>ping_iterator_get_info</b> returns zero if it succeeds.</p>
<p><b>EINVAL</b> is returned if the value passed as <i>info</i> is unknown. Both, <i>buffer</i> and <i>buffer_len</i>, will be left untouched in this case.</p>
<p>If the requested information didn't fit into <i>buffer</i> then the size that would have been needed is written into <i>buffer_len</i>; <i>buffer</i> itself is left untouched. The return value is <b>ENOMEM</b> in this case.</p> <h2>SEE ALSO</h2>
<p><b>ping_iterator_get</b>(3), <b>liboping</b>(3)</p> <h2>AUTHOR</h2>
<p>liboping is written by Florian &quot;octo&quot; Forster &lt;ff at octo.it&gt;. Its homepage can be found at &lt;http://noping.cc/&gt;.</p>
<p>Copyright (c) 2006-2017 by Florian &quot;octo&quot; Forster.</p>
