---
title: "Net::DNS::RR::NSEC(3)"
name: "net-dns-rr-nsec"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-nsec/"
description: "Net::DNS::RR::NSEC – DNS NSEC resource record"
---

<p>Net::DNS::RR::NSEC – DNS NSEC resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new( 'name NSEC nxtdname typelist' );</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNSSEC NSEC resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>nxtdname</h3>
<pre>        $nxtdname = $rr-&gt;nxtdname;
        $rr-&gt;nxtdname( $nxtdname );
</pre>
<p>The Next Domain field contains the next owner name (in the canonical ordering of the zone) that has authoritative data or contains a delegation point NS RRset.</p> <h3>typelist</h3>
<pre>        @typelist = $rr-&gt;typelist;
        $typelist = $rr-&gt;typelist;
</pre>
<p><b>typelist()</b> identifies the RRset types that exist at the NSEC RR owner name. When called in scalar context, the list is interpolated into a string.</p> <h3>typemap</h3>
<pre>        $exists = $rr-&gt;typemap($rrtype);
</pre>
<p><b>typemap()</b> returns a Boolean true value if the specified RRtype occurs in the type bitmap of the NSEC record.</p> <h3>match</h3>
<pre>        $matched = $rr-&gt;match( 'example.foo' );
</pre>
<p><b>match()</b> returns a Boolean true value if the canonical form of the name argument matches the canonical owner name of the NSEC RR.</p> <h3>covers</h3>
<pre>        $covered = $rr-&gt;covers( 'example.foo' );
</pre>
<p><b>covers()</b> returns a Boolean true value if the canonical form of the name, or one of its ancestors, falls between the owner name and the nxtdname field of the NSEC record.</p> <h3>encloser, nextcloser, wildcard</h3>
<pre>        $encloser = $rr-&gt;encloser( 'example.foo' );
        print &quot;encloser: $encloser\n&quot; if $encloser;
</pre>
<p><b>encloser()</b> returns the name of a provable encloser of the query name argument obtained from the NSEC RR.</p>
<p><b>nextcloser()</b> returns the next closer name, which is one label longer than the closest encloser. This is only valid after <b>encloser()</b> has returned a valid domain name.</p>
<p><b>wildcard()</b> returns the unexpanded wildcard name from which the next closer name was possibly synthesised. This is only valid after <b>encloser()</b> has returned a valid domain name.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2001-2005 RIPE NCC. Author Olaf M. Kolkman</p>
<p>Portions Copyright (c)2018-2019 Dick Franks</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR <b>RFC4034</b>(4) &lt;https://iana.org/go/rfc4034#section-4&gt; RFC9077 &lt;https://iana.org/go/rfc9077&gt;</p>
