---
title: "Net::DNS::RR::DS(3)"
name: "net-dns-rr-ds"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-ds/"
description: "Net::DNS::RR::DS – DNS DS resource record"
---

<p>Net::DNS::RR::DS – DNS DS resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name DS keytag algorithm digtype digest');
        use Net::DNS::SEC;
        $ds = Net::DNS::RR::DS-&gt;create(
                        $dnskeyrr,
                        digtype =&gt; 'SHA256',
                        ttl     =&gt; 3600
                        );</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Delegation Signer (DS) resource record.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>keytag</h3>
<pre>        $keytag = $rr-&gt;keytag;
        $rr-&gt;keytag( $keytag );
</pre>
<p>The 16-bit numerical key tag of the key. (RFC2535 4.1.6)</p> <h3>algorithm</h3>
<pre>        $algorithm = $rr-&gt;algorithm;
        $rr-&gt;algorithm( $algorithm );
</pre>
<p>Decimal representation of the 8-bit algorithm field.</p>
<p><b>algorithm()</b> may also be invoked as a class method or simple function to perform mnemonic and numeric code translation.</p> <h3>digtype</h3>
<pre>        $digtype = $rr-&gt;digtype;
        $rr-&gt;digtype( $digtype );
</pre>
<p>Decimal representation of the 8-bit digest type field.</p>
<p><b>digtype()</b> may also be invoked as a class method or simple function to perform mnemonic and numeric code translation.</p> <h3>digest</h3>
<pre>        $digest = $rr-&gt;digest;
        $rr-&gt;digest( $digest );
</pre>
<p>Hexadecimal representation of the digest over the label and key.</p> <h3>digestbin</h3>
<pre>        $digestbin = $rr-&gt;digestbin;
        $rr-&gt;digestbin( $digestbin );
</pre>
<p>Binary representation of the digest over the label and key.</p> <h3>babble</h3>
<pre>        print $rr-&gt;babble;
</pre>
<p>The <b>babble()</b> method returns the 'BubbleBabble' representation of the digest if the Digest::BubbleBabble package is available, otherwise an empty string is returned.</p>
<p>BubbleBabble represents a message digest as a string of plausible words, to make the digest easier to verify. The &quot;words&quot; are not necessarily real words, but they look more like words than a string of hex characters.</p>
<p>The 'BubbleBabble' string is appended as a comment when the string method is called.</p> <h3>create</h3>
<pre>        use Net::DNS::SEC;
        $dsrr = Net::DNS::RR::DS-&gt;create( $keyrr, digtype =&gt; 'SHA-256' );
        $keyrr-&gt;print;
        $dsrr-&gt;print;
</pre>
<p>This constructor takes a DNSKEY argument and will return the corresponding DS RR constructed using the specified algorithm.</p>
<p>The digest algorithm defaults to SHA-1.</p> <h3>verify</h3>
<pre>        $verify = $dsrr-&gt;verify($keyrr);
</pre>
<p>The boolean verify method will return true if the hash over the key RR provided as the argument conforms to the data in the DS itself i.e. the DS points to the DNSKEY from the argument.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2001-2005 RIPE NCC. Author Olaf M. Kolkman</p>
<p>Portions Copyright (c)2013,2021 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR <b>RFC4034</b>(5) &lt;https://iana.org/go/rfc4034#section-5&gt;</p>
<p>Digest Types &lt;https://iana.org/assignments/ds-rr-types&gt;</p>
<p>Algorithm Numbers &lt;https://iana.org/assignments/dns-sec-alg-numbers&gt;</p>
