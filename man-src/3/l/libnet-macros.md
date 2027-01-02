---
title: "libnet-macros(3)"
name: "libnet-macros"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libnet-macros/"
description: "libnet-macros.h – libnet macros and symbolic constants"
---

<p>libnet-macros.h – libnet macros and symbolic constants</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define LIBNET_DONT_RESOLVE 0
#define LIBNET_RESOLVE 1
#define LIBNET_ON 0
#define LIBNET_OFF 1
#define IN6ADDR_ERROR_INIT
#define LIBNET_PR2 0
#define LIBNET_MAX_PACKET 0xffff
#define LIBNET_ERRBUF_SIZE 0x100
#define LIBNET_MAXOPTION_SIZE 0x28
#define for_each_context_in_cq(l) for (l = libnet_cq_head(); libnet_cq_last(); l = libnet_cq_next())</code></pre><h2>Detailed Description</h2>
<p>libnet macros and symbolic constants</p>

 <h2>Macro Definition Documentation</h2> <h3>#define for_each_context_in_cq(l) for (l = <b>libnet_cq_head</b>(); <b>libnet_cq_last</b>(); l = <b>libnet_cq_next</b>())</h3>
<p>Provides an interface to iterate through the context queue of libnet contexts. Before calling this macro, be sure to set the queue using <b>libnet_cq_head()</b>.</p> <h3>#define IN6ADDR_ERROR_INIT</h3>
<p><b>Value:</b>.PP</p>
<pre>                                 { { { 0xff, 0xff, 0xff, 0xff, 0xff, 0xff, 0xff, \
                                 0xff, 0xff, 0xff, 0xff, 0xff, 0xff, 0xff, \
                                 0xff, 0xff } } }</pre>
<p>IPv6 error code</p> <h3>#define LIBNET_DONT_RESOLVE 0</h3>
<p>Used for libnet's name resolution functions, specifies that no DNS lookups should be performed and the IP address should be kept in numeric form.</p> <h3>#define LIBNET_ERRBUF_SIZE 0x100</h3>
<p>The libnet error buffer is 256 bytes long.</p> <h3>#define LIBNET_MAX_PACKET 0xffff</h3>
<p>The biggest an IP packet can be -- 65,535 bytes.</p> <h3>#define LIBNET_MAXOPTION_SIZE 0x28</h3>
<p>IP and TCP options can be up to 40 bytes long.</p> <h3>#define LIBNET_OFF 1</h3>
<p>Used several places, to specify 'on' or 'one'</p> <h3>#define LIBNET_ON 0</h3>
<p>Used several places, to specify 'on' or 'one'</p> <h3>#define LIBNET_PR2 0</h3>
<p>Used for <b>libnet_get_prand()</b> to specify function disposition</p> <h3>#define LIBNET_RESOLVE 1</h3>
<p>Used for libnet's name resolution functions, specifies that a DNS lookup can be performed if needed to resolve the IP address to a canonical form.</p> <h2>SEE ALSO</h2>
<p>libnet(3)</p> <h2>AUTHORS</h2>
<p>The original author of libnet is Mike D. Schiffman.</p>
<p>libnet has been maintained and extensively enhanced since 2009 by Sam Roberts.</p>
<p>It is maintained by the Libnet Developer Community at GitHub.</p>
<p> &lt;https://github.com/libnet/libnet&gt;</p> <h2>BUGS</h2>
<p>Suggestions, bug reports/fixes, and pull requests, see:</p>
<p> &lt;https://github.com/libnet/libnet/issues&gt;</p> <h2>COPYRIGHT</h2>
<p>libnet is licensed under the 2-Clause BSD License.</p> <h2>SEE ALSO</h2>
<p>libnet(3)</p> <h2>AUTHORS</h2>
<p>The original author of libnet is Mike D. Schiffman.</p>
<p>libnet has been maintained and extensively enhanced since 2009 by Sam Roberts.</p>
<p>It is maintained by the Libnet Developer Community at GitHub.</p>
<p> &lt;https://github.com/libnet/libnet&gt;</p> <h2>BUGS</h2>
<p>Suggestions, bug reports/fixes, and pull requests, see:</p>
<p> &lt;https://github.com/libnet/libnet/issues&gt;</p> <h2>COPYRIGHT</h2>
<p>libnet is licensed under the 2-Clause BSD License.</p> <h2>SEE ALSO</h2>
<p>libnet(3)</p> <h2>AUTHORS</h2>
<p>The original author of libnet is Mike D. Schiffman.</p>
<p>libnet has been maintained and extensively enhanced since 2009 by Sam Roberts.</p>
<p>It is maintained by the Libnet Developer Community at GitHub.</p>
<p> &lt;https://github.com/libnet/libnet&gt;</p> <h2>BUGS</h2>
<p>Suggestions, bug reports/fixes, and pull requests, see:</p>
<p> &lt;https://github.com/libnet/libnet/issues&gt;</p> <h2>COPYRIGHT</h2>
<p>libnet is licensed under the 2-Clause BSD License.</p>
