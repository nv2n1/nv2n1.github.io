---
title: "Net::DNS::Domain(3)"
name: "net-dns-domain"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-domain/"
description: "Net::DNS::Domain – DNS domains"
---

<p>Net::DNS::Domain – DNS domains</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS::Domain;
        $domain = Net::DNS::Domain-&gt;new('example.com');
        $name   = $domain-&gt;name;</code></pre><h2>DESCRIPTION</h2>
<p>The Net::DNS::Domain module implements a class of abstract DNS domain objects with associated class and instance methods.</p>
<p>Each domain object instance represents a single DNS domain which has a fixed identity throughout its lifetime.</p>
<p>Internally, the primary representation is a (possibly empty) list of ASCII domain name labels, and optional link to an origin domain object topologically closer to the DNS root.</p>
<p>The computational expense of Unicode character-set conversion is partially mitigated by use of caches.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        $object = Net::DNS::Domain-&gt;new('example.com');
</pre>
<p>Creates a domain object which represents the DNS domain specified by the character string argument. The argument consists of a sequence of labels delimited by dots.</p>
<p>A character preceded by \ represents itself, without any special interpretation.</p>
<p>Arbitrary 8-bit codes can be represented by \ followed by exactly three decimal digits. Character code points are ASCII, irrespective of the character coding scheme employed by the underlying platform.</p>
<p>Argument string literals should be delimited by single quotes to avoid escape sequences being interpreted as octal character codes by the Perl compiler.</p>
<p>The character string presentation format follows the conventions for zone files described in RFC1035.</p>
<p>Users should be aware that non-ASCII domain names will be transcoded to NFC before encoding, which is an irreversible process.</p> <h3>name</h3>
<pre>        $name = $domain-&gt;name;
</pre>
<p>Returns the domain name as a character string corresponding to the &quot;common interpretation&quot; to which RFC1034, 3.1, paragraph 9 alludes.</p>
<p>Character escape sequences are used to represent a dot inside a domain name label and the escape character itself.</p>
<p>Any non-printable code point is represented using the appropriate numerical escape sequence.</p> <h3>fqdn</h3>
<pre>        $fqdn = $domain-&gt;fqdn;
</pre>
<p>Returns a character string containing the fully qualified domain name, including the trailing dot.</p> <h3>xname</h3>
<pre>        $xname = $domain-&gt;xname;
</pre>
<p>Interprets an extended name containing Unicode domain name labels encoded as Punycode A-labels.</p>
<p>If decoding is not possible, the ACE encoded name is returned.</p> <h3>label</h3>
<pre>        @label = $domain-&gt;label;
</pre>
<p>Identifies the domain by means of a list of domain labels.</p> <h3>string</h3>
<pre>        $string = $object-&gt;string;
</pre>
<p>Returns a character string containing the fully qualified domain name as it appears in a zone file.</p>
<p>Characters which are recognised by RFC1035 zone file syntax are represented by the appropriate escape sequence.</p> <h3>origin</h3>
<pre>        $create = Net::DNS::Domain-&gt;origin( $ORIGIN );
        $result = &amp;$create( sub{ Net::DNS::RR-&gt;new( 'mx MX 10 a' ); } );
        $expect = Net::DNS::RR-&gt;new( &quot;mx.$ORIGIN. MX 10 a.$ORIGIN.&quot; );
</pre>
<p>Class method which returns a reference to a subroutine wrapper which executes a given constructor in a dynamically scoped context where relative names become descendents of the specified $ORIGIN.</p> <h2>BUGS</h2>
<p>Coding strategy is intended to avoid creating unnecessary argument lists and stack frames. This improves efficiency at the expense of code readability.</p>
<p>Platform specific character coding features are conditionally compiled into the code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2009-2011,2017 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::LibIDN2 RFC1034 &lt;https://iana.org/go/rfc1034&gt; RFC1035 &lt;https://iana.org/go/rfc1035&gt; RFC5891 &lt;https://iana.org/go/rfc5891&gt;</p>
