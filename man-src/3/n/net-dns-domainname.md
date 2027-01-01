---
title: "Net::DNS::DomainName(3)"
name: "net-dns-domainname"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-domainname/"
description: "Net::DNS::DomainName – DNS name representation"
---

<p>Net::DNS::DomainName – DNS name representation</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS::DomainName;
        $object = Net::DNS::DomainName-&gt;new('example.com');
        $name = $object-&gt;name;
        $data = $object-&gt;encode;
        ( $object, $next ) = Net::DNS::DomainName-&gt;decode( \$data, $offset );</code></pre><h2>DESCRIPTION</h2>
<p>The Net::DNS::DomainName module implements the concrete representation of DNS domain names used within DNS packets.</p>
<p>Net::DNS::DomainName defines methods for encoding and decoding wire format octet strings. All other behaviour is inherited from Net::DNS::Domain.</p>
<p>The Net::DNS::DomainName1035 and Net::DNS::DomainName2535 packages implement disjoint domain name subtypes which provide the name compression and canonicalisation specified by RFC1035 and RFC2535. These are necessary to meet the backward compatibility requirements introduced by RFC3597.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        $object = Net::DNS::DomainName-&gt;new('example.com');
</pre>
<p>Creates a domain name object which identifies the domain specified by the character string argument.</p> <h3>decode</h3>
<pre>        $object = Net::DNS::DomainName-&gt;decode( \$buffer, $offset, $hash );
        ( $object, $next ) = Net::DNS::DomainName-&gt;decode( \$buffer, $offset, $hash );
</pre>
<p>Creates a domain name object which represents the DNS domain name identified by the wire-format data at the indicated offset within the data buffer.</p>
<p>The argument list consists of a reference to a scalar containing the wire-format data and specified offset. The optional reference to a hash table provides improved efficiency of decoding compressed names by exploiting already cached compression pointers.</p>
<p>The returned offset value indicates the start of the next item in the data buffer.</p> <h3>encode</h3>
<pre>        $data = $object-&gt;encode;
</pre>
<p>Returns the wire-format representation of the domain name suitable for inclusion in a DNS packet buffer.</p> <h3>canonical</h3>
<pre>        $data = $object-&gt;canonical;
</pre>
<p>Returns the canonical wire-format representation of the domain name as defined in RFC2535(8.1).</p> <h2>Net::DNS::DomainName1035</h2>
<p>Net::DNS::DomainName1035 implements a subclass of domain name objects which are to be encoded using the compressed wire format defined in RFC1035.</p>

<pre>        $data = $object-&gt;encode( $offset, $hash );
</pre>
<p>The arguments are the offset within the packet data where the domain name is to be stored and a reference to a hash table used to index compressed names within the packet.</p>
<p>Note that RFC3597 implies that only the RR types defined in RFC1035(3.3) are eligible for compression of domain names occuring in RDATA.</p>
<p>If the hash reference is undefined, <b>encode()</b> returns the lower case uncompressed canonical representation defined in RFC2535(8.1).</p> <h2>Net::DNS::DomainName2535</h2>
<p>Net::DNS::DomainName2535 implements a subclass of domain name objects which are to be encoded using uncompressed wire format.</p>

<pre>        $data = $object-&gt;encode( $offset, $hash );
</pre>
<p>The arguments are the offset within the packet data where the domain name is to be stored and a reference to a hash table used to index names already encoded within the packet.</p>
<p>If the hash reference is undefined, <b>encode()</b> returns the lower case uncompressed canonical representation defined in RFC2535(8.1).</p>
<p>Note that RFC3597, and latterly RFC4034, specifies that the lower case canonical form is to be used for RR types defined prior to RFC3597.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2009-2011 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::Domain RFC1035 &lt;https://iana.org/go/rfc1035&gt; RFC2535 &lt;https://iana.org/go/rfc2535&gt; RFC3597 &lt;https://iana.org/go/rfc3597&gt; RFC4034 &lt;https://iana.org/go/rfc4034&gt;</p>
