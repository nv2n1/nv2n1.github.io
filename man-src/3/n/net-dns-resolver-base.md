---
title: "Net::DNS::Resolver::Base(3)"
name: "net-dns-resolver-base"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-resolver-base/"
description: "Net::DNS::Resolver::Base – DNS resolver base class"
---

<p>Net::DNS::Resolver::Base – DNS resolver base class</p> <h2>SYNOPSIS</h2>
<pre><code>        use base qw(Net::DNS::Resolver::Base);</code></pre><h2>DESCRIPTION</h2>
<p>This class is the common base class for the different platform sub-classes of Net::DNS::Resolver.</p>
<p>No user serviceable parts inside, see Net::DNS::Resolver for all your resolving needs.</p> <h2>METHODS</h2> <h3>new, domain, searchlist, nameserver, nameservers,</h3> <h3>search, query, send, bgsend, bgbusy, bgread, axfr,</h3> <h3>force_v4, force_v6, prefer_v4, prefer_v6,</h3> <h3>dnssec, srcaddr, tsig, udppacketsize,</h3> <h3>print, string, errorstring, replyfrom</h3>
<p>See Net::DNS::Resolver.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2003,2004 Chris Reinhardt.</p>
<p>Portions Copyright (c)2005 Olaf Kolkman.</p>
<p>Portions Copyright (c)2014-2017 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::Resolver</p>
