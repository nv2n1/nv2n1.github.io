---
title: "ping_setopt(3)"
name: "ping_setopt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ping_setopt/"
description: "ping_setopt – Set options for a liboping object"
---

<p>ping_setopt – Set options for a liboping object</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;oping.h&gt;
  int ping_setopt (pingobj_t *obj, int opt, void *val);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ping_setopt</b> method sets options that apply to all hosts associated with the object <i>obj</i> and hosts that are yet to be added to the object.</p>
<p>The <i>obj</i> argument is a pointer to an <i>liboping</i> object, as returned by <b>ping_construct</b>(3).</p>
<p>The <i>opt</i> argument specifies the option to set. Use one of the following constants. You can check if the required constant is supported by the library at compile time using &quot;#ifdef&quot;. It is recommended to check for desired features using the &quot;OPING_VERSION&quot; define.</p>
<dl> 
<dt><b>PING_OPT_TIMEOUT</b></dt> 
<dd>The time to wait for a &quot;echo reply&quot; to be received; in seconds. In this case the memory pointed to by <i>val</i> is interpreted as a double value and must be greater than zero. The default is <b>PING_DEF_TIMEOUT</b>.</dd> 
<dt><b>PING_OPT_TTL</b></dt> 
<dd>The value written into the time-to-live (= TTL) field of generated ICMP packets. The memory pointed to by <i>val</i> is interpreted as an integer. Valid values are 1 through 255. Default is <b>PING_DEF_TTL</b>.</dd> 
<dt><b>PING_OPT_AF</b></dt> 
<dd>The address family to use. The memory pointed to by <i>val</i> is interpreted as an integer and must be either <b>AF_UNSPEC</b>, <b>AF_INET</b>, or <b>AF_INET6</b>. This option only affects hosts that are being added <b>after</b> this option has been set. Default is <b>PING_DEF_AF</b>. If you change this option, and a source address is set (see <b>PING_OPT_SOURCE</b>) that setting will be reset.</dd> 
<dt><b>PING_OPT_DATA</b></dt> 
<dd>Set the data to send. The value passed must be a char-pointer to a null-terminated string. By default a 56 byte long string is used so that the packet size of an ICMPv4 packet is exactly 64 bytes. That's the behavior of the <b>ping</b>(1) command.</dd> 
<dt><b>PING_OPT_SOURCE</b></dt> 
<dd>Set the source address to use. The value passed must be a char-pointer to a null-terminated string specifying either a numerical network address or network hostname. This option will ignore the address family setting (as set with <b>PING_OPT_AF</b>) and will set the object's address family according to the source address assigned.</dd> 
<dt><b>PING_OPT_DEVICE</b></dt> 
<dd>Set the outgoing network device to be used. The value passed must be a char-pointer to a null-terminated string specifying an interface name (e. g. &quot;eth0&quot;). Please note that this might not be supported by all operating systems. In that case, <b>ping_setopt</b> sets the error to &quot;operation not supported&quot;.</dd> 
<dt><b>PING_OPT_QOS</b></dt> 
<dd>Sets the <i>Quality of Service</i> flags that should be used when crafting ICMP and ICMPv6 packets. The memory pointed to by <i>val</i> is interpreted as a &quot;uint8_t&quot;. The byte is passed to <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) without modification, using the &quot;IP_TOS&quot; (IPv4) or &quot;IPV6_TCLASS&quot; (IPv6) option. It is the caller's responsibility to chose a valid bit combination. For details, read the <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7) and <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7) manual pages, as well as <i>RFC 2474</i>.</dd> 
<dt><b>PING_OPT_MARK</b></dt> 
<dd>Mark (as in netfilter) outgoing packets using the SO_MARK socket option. Takes an int* pointer as a value. Setting this requires CAP_NET_ADMIN under Linux. Fails with &quot;operation not supported&quot; on platforms which don't have SO_MARK.</dd>
</dl>
<p>The <i>val</i> argument is a pointer to the new value. It must not be NULL. It is dereferenced depending on the value of the <i>opt</i> argument, see above. The memory pointed to by <i>val</i> is not changed.</p> <h2>RETURN VALUE</h2>
<p><b>ping_setopt</b> returns zero upon success or less than zero upon failure.</p> <h2>SEE ALSO</h2>
<p><b>ping_construct</b>(3), <b>liboping</b>(3)</p> <h2>AUTHOR</h2>
<p>liboping is written by Florian &quot;octo&quot; Forster &lt;ff at octo.it&gt;. Its homepage can be found at &lt;http://noping.cc/&gt;.</p>
<p>Copyright (c) 2006-2017 by Florian &quot;octo&quot; Forster.</p>
