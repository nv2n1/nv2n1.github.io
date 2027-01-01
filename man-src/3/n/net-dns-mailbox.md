---
title: "Net::DNS::Mailbox(3)"
name: "net-dns-mailbox"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-mailbox/"
description: "Net::DNS::Mailbox – DNS mailbox representation"
---

<p>Net::DNS::Mailbox – DNS mailbox representation</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS::Mailbox;
        $mailbox = Net::DNS::Mailbox-&gt;new('user@example.com');
        $address = $mailbox-&gt;address;</code></pre><h2>DESCRIPTION</h2>
<p>The Net::DNS::Mailbox module implements a subclass of DNS domain name objects representing the DNS coded form of RFC822 mailbox address.</p>
<p>The Net::DNS::Mailbox1035 and Net::DNS::Mailbox2535 packages implement mailbox representation subtypes which provide the name compression and canonicalisation specified by RFC1035 and RFC2535. These are necessary to meet the backward compatibility requirements introduced by RFC3597.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        $mailbox = Net::DNS::Mailbox-&gt;new('John Doe &lt;john.doe@example.com&gt;');
        $mailbox = Net::DNS::Mailbox-&gt;new('john.doe@example.com');
        $mailbox = Net::DNS::Mailbox-&gt;new('john\.doe.example.com');
</pre>
<p>Creates a mailbox object representing the RFC822 mail address specified by the character string argument. An encoded domain name is also accepted for backward compatibility with Net::DNS 0.68 and earlier.</p>
<p>The argument string consists of printable characters from the 7-bit ASCII repertoire.</p> <h3>address</h3>
<pre>        $address = $mailbox-&gt;address;
</pre>
<p>Returns a character string containing the RFC822 mailbox address corresponding to the encoded domain name representation described in RFC1035 section 8.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2009,2012 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::DomainName RFC1035 &lt;https://iana.org/go/rfc1035&gt; RFC5322 &lt;https://iana.org/go/rfc5322&gt;</p>
