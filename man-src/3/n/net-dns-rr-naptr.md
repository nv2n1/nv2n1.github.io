---
title: "Net::DNS::RR::NAPTR(3)"
name: "net-dns-rr-naptr"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-naptr/"
description: "Net::DNS::RR::NAPTR – DNS NAPTR resource record"
---

<p>Net::DNS::RR::NAPTR – DNS NAPTR resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name NAPTR ( order preference
                        flags service regexp replacement )');</code></pre><h2>DESCRIPTION</h2>
<p>DNS Naming Authority Pointer (NAPTR) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>order</h3>
<pre>        $order = $rr-&gt;order;
        $rr-&gt;order( $order );
</pre>
<p>A 16-bit unsigned integer specifying the order in which the NAPTR records must be processed to ensure the correct ordering of rules. Low numbers are processed before high numbers.</p> <h3>preference</h3>
<pre>        $preference = $rr-&gt;preference;
        $rr-&gt;preference( $preference );
</pre>
<p>A 16-bit unsigned integer that specifies the order in which NAPTR records with equal &quot;order&quot; values should be processed, low numbers being processed before high numbers.</p> <h3>flags</h3>
<pre>        $flags = $rr-&gt;flags;
        $rr-&gt;flags( $flags );
</pre>
<p>A string containing flags to control aspects of the rewriting and interpretation of the fields in the record. Flags are single characters from the set [A-Z0-9].</p> <h3>service</h3>
<pre>        $service = $rr-&gt;service;
        $rr-&gt;service( $service );
</pre>
<p>Specifies the service(s) available down this rewrite path. It may also specify the protocol used to communicate with the service.</p> <h3>regexp</h3>
<pre>        $regexp = $rr-&gt;regexp;
        $rr-&gt;regexp;
</pre>
<p>A string containing a substitution expression that is applied to the original string held by the client in order to construct the next domain name to lookup.</p> <h3>replacement</h3>
<pre>        $replacement = $rr-&gt;replacement;
        $rr-&gt;replacement( $replacement );
</pre>
<p>The next NAME to query for NAPTR, SRV, or address records depending on the value of the flags field.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997 Michael Fuhr.</p>
<p>Portions Copyright (c)2005 Olaf Kolkman, NLnet Labs.</p>
<p>Based on code contributed by Ryan Moats.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC3403 &lt;https://iana.org/go/rfc3403&gt;</p>
