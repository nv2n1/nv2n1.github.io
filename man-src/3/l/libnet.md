---
title: "libnet(3)"
name: "libnet"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libnet/"
description: "libnet – A C library for packet creation and injection"
---

<p>libnet – A C library for packet creation and injection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libnet.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>libnet is a packet assembly library that provides a portable interface for packet creation and injection.</p>
<p>It is a high-level API that allows an application programmer to construct and inject network packets. libnet provides a simplified interface for low-level network packet shaping, handling and injection.</p>
<p>libnet hides much of the tedium of packet creation from the application programmer such as multiplexing, buffer management, arcane packet header information, byte-ordering, OS-dependent issues, and much more. libnet features portable packet creation interfaces at the IP and link layer, as well as a host of supplementary and complementary functionality. Using libnet, quick and simple packet assembly applications can be whipped up with little effort. With a bit more time, more complex programs can be written (<b><a href="/docs/linux/man/8-traceroute/">traceroute</a></b>(8) and <b><a href="/docs/linux/man/8-ping/">ping</a></b>(8) were easily rewritten using libnet and <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3).</p>
<p>When building applications with libnet we recommend using <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) to detect the precense and required version of libnet. The <b>libnet-config</b>(1) script is still bundled in the libnet distribution, but is considered to be deprecated in favor of <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1). Both can be used to get compiler and linker flags of the installed libnet library, as well as provide other useful information. For applications using GNU autotools, we recommend using the PKG_PROG_PKG_CONFIG and PKG_CHECK_MODULES m4 macros.</p>
<p><b>NOTE</b>: If you are writing your application with libnet, include <i>libnet.h</i>, which will include any additional header for you, rather than including <i>libnet/libnet-functions.h</i>, <i>libnet/libnet-macros.h</i> or any of the others.</p> <h2>BACKWARDS COMPATIBILITY</h2>
<p>Your old code (circa libnet <b>1.0.x</b>) WILL NOT WORK with libnet&gt; <b>&gt;=1.1.x</b>. See <b>doc/MIGRATION.md</b> for easy steps on porting your old code.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1), <b>libnet-config</b>(1), <b>libnet-functions</b>(3), <b>libnet-macros</b>(3)</p> <h2>AUTHORS</h2>
<p>The original author of libnet is Mike D. Schiffman.</p>
<p>libnet has been maintained and extensively enhanced since 2009 by Sam Roberts. It is currently maintained by the Libnet Maintainers at GitHub:</p>

<pre>        &lt;https://github.com/libnet/libnet&gt;
</pre> <h2>BUGS</h2>
<p>Suggestions, bug reports/fixes, and pull requests, see:</p>

<pre>        &lt;https://github.com/libnet/libnet/issues&gt;
</pre> <h2>COPYRIGHT</h2>
<p>libnet is licensed under the 3-Clause BSD License.</p>
