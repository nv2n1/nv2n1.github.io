---
title: "Net::DNS::RR::APL(3)"
name: "net-dns-rr-apl"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-apl/"
description: "Net::DNS::RR::APL – DNS APL resource record"
---

<p>Net::DNS::RR::APL – DNS APL resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name IN APL aplist');</code></pre><h2>DESCRIPTION</h2>
<p>DNS Address Prefix List (APL) record</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>aplist</h3>
<pre>        @aplist = $rr-&gt;aplist;
        
        @aplist = $rr-&gt;aplist( '1:192.168.32.0/21', '!1:192.168.38.0/28' );
        
        @aplist = $rr-&gt;aplist( '1:224.0.0.0/4', '2:FF00:0:0:0:0:0:0:0/8' );
        
        @aplist = $rr-&gt;aplist(
                        negate  =&gt; 1,
                        family  =&gt; 1,
                        address =&gt; '192.168.38.0',
                        prefix  =&gt; 28,
                        );
</pre>
<p>Ordered, possibly empty, list of address prefix items. Additional items, if present, are appended to the existing list with neither prefix aggregation nor reordering.</p> <h3>Net::DNS::RR::APL::Item</h3>
<p>Each element of the prefix list is a Net::DNS::RR::APL::Item object which is inextricably bound to the APL record which created it.</p> <h3>negate</h3>
<pre>        $rr-&gt;negate(1);
        if ( $rr-&gt;negate ) {
                ...
        }
</pre>
<p>Boolean attribute indicating the prefix to be an address range exclusion.</p> <h3>family</h3>
<pre>        $family = $rr-&gt;family;
        $rr-&gt;family( $family );
</pre>
<p>Address family discriminant.</p> <h3>prefix</h3>
<pre>        $prefix = $rr-&gt;prefix;
        $rr-&gt;prefix( $prefix );
</pre>
<p>Number of bits comprising the address prefix.</p> <h3>address</h3>
<pre>        $address = $object-&gt;address;
</pre>
<p>Address portion of the prefix list item.</p> <h3>string</h3>
<pre>        $string = $object-&gt;string;
</pre>
<p>Returns the prefix list item in the form required in zone files.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2008 Olaf Kolkman, NLnet Labs.</p>
<p>Portions Copyright (c)2011,2017 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC3123 &lt;https://iana.org/go/rfc3123&gt;</p>
