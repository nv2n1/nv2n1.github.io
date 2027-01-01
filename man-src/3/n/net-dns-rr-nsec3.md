---
title: "Net::DNS::RR::NSEC3(3)"
name: "net-dns-rr-nsec3"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-nsec3/"
description: "Net::DNS::RR::NSEC3 – DNS NSEC3 resource record"
---

<p>Net::DNS::RR::NSEC3 – DNS NSEC3 resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name NSEC3 algorithm flags iterations salt hnxtname');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNSSEC NSEC3 resource records.</p>
<p>The NSEC3 Resource Record (RR) provides authenticated denial of existence for DNS Resource Record Sets.</p>
<p>The NSEC3 RR lists RR types present at the original owner name of the NSEC3 RR. It includes the next hashed owner name in the hash order of the zone. The complete set of NSEC3 RRs in a zone indicates which RRSets exist for the original owner name of the RR and form a chain of hashed owner names in the zone.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>algorithm</h3>
<pre>        $algorithm = $rr-&gt;algorithm;
        $rr-&gt;algorithm( $algorithm );
</pre>
<p>The 8-bit algorithm field is represented as an unsigned decimal integer, but may be specified using the algorithm mnemonic.</p>
<p><b>algorithm()</b> may also be invoked as a class method or simple function to perform mnemonic and numeric code translation.</p> <h3>flags</h3>
<pre>        $flags = $rr-&gt;flags;
        $rr-&gt;flags( $flags );
</pre>
<p>The Flags field is an unsigned decimal integer interpreted as eight concatenated Boolean values.</p>
<dl> 
<dt>optout</dt> 
<dd> <pre>        $rr-&gt;optout(1);
        if ( $rr-&gt;optout ) {
                ...
        }
    </pre> <p>Boolean Opt Out flag.</p> </dd>
</dl> <h3>iterations</h3>
<pre>        $iterations = $rr-&gt;iterations;
        $rr-&gt;iterations( $iterations );
</pre>
<p>The Iterations field is represented as an unsigned decimal integer. The value is between 0 and 65535, inclusive.</p> <h3>salt</h3>
<pre>        $salt = $rr-&gt;salt;
        $rr-&gt;salt( $salt );
</pre>
<p>The Salt field is represented as a contiguous sequence of hexadecimal digits. A &quot;-&quot; (unquoted) is used in string format to indicate that the salt field is absent.</p> <h3>saltbin</h3>
<pre>        $saltbin = $rr-&gt;saltbin;
        $rr-&gt;saltbin( $saltbin );
</pre>
<p>The Salt field as a sequence of octets.</p> <h3>hnxtname</h3>
<pre>        $hnxtname = $rr-&gt;hnxtname;
        $rr-&gt;hnxtname( $hnxtname );
</pre>
<p>The Next Hashed Owner Name field points to the next node that has authoritative data or contains a delegation point NS RRset.</p> <h3>typelist</h3>
<pre>        @typelist = $rr-&gt;typelist;
        $typelist = $rr-&gt;typelist;
        $rr-&gt;typelist( @typelist );
</pre>
<p><b>typelist()</b> identifies the RRset types that exist at the domain name matched by the NSEC3 RR. When called in scalar context, the list is interpolated into a string.</p> <h3>typemap</h3>
<pre>        $exists = $rr-&gt;typemap($rrtype);
</pre>
<p><b>typemap()</b> returns a Boolean true value if the specified RRtype occurs in the type bitmap of the NSEC3 record.</p> <h3>match</h3>
<pre>        $matched = $rr-&gt;match( 'example.foo' );
</pre>
<p><b>match()</b> returns a Boolean true value if the hash of the domain name argument matches the hashed owner name of the NSEC3 RR.</p> <h3>covers</h3>
<pre>        $covered = $rr-&gt;covers( 'example.foo' );
</pre>
<p><b>covers()</b> returns a Boolean true value if the hash of the domain name argument, or ancestor of that name, falls between the owner name and the next hashed owner name of the NSEC3 RR.</p> <h3>encloser, nextcloser, wildcard</h3>
<pre>        $encloser = $rr-&gt;encloser( 'example.foo' );
        print &quot;encloser: $encloser\n&quot; if $encloser;
</pre>
<p><b>encloser()</b> returns the name of a provable encloser of the query name argument obtained from the NSEC3 RR.</p>
<p><b>nextcloser()</b> returns the next closer name, which is one label longer than the closest encloser. This is only valid after <b>encloser()</b> has returned a valid domain name.</p>
<p><b>wildcard()</b> returns the unexpanded wildcard name from which the next closer name was possibly synthesised. This is only valid after <b>encloser()</b> has returned a valid domain name.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2017,2018 Dick Franks</p>
<p>Portions Copyright (c)2007,2008 NLnet Labs. Author Olaf M. Kolkman</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR <b>RFC5155</b>(3) &lt;https://iana.org/go/rfc5155#section-3&gt; RFC9077 &lt;https://iana.org/go/rfc9077&gt;</p>
<p>Hash Algorithms &lt;https://iana.org/assignments/dnssec-nsec3-parameters&gt;</p>
