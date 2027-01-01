---
title: "Net::DNS::RR::URI(3)"
name: "net-dns-rr-uri"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-uri/"
description: "Net::DNS::RR::URI – DNS URI resource record"
---

<p>Net::DNS::RR::URI – DNS URI resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name URI priority weight target');</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Service (URI) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>priority</h3>
<pre>        $priority = $rr-&gt;priority;
        $rr-&gt;priority( $priority );
</pre>
<p>The priority of the target URI in this RR. The range of this number is 0-65535. A client MUST attempt to contact the URI with the lowest-numbered priority it can reach; weighted selection being used to distribute load across targets with equal priority.</p> <h3>weight</h3>
<pre>        $weight = $rr-&gt;weight;
        $rr-&gt;weight( $weight );
</pre>
<p>A server selection mechanism. The weight field specifies a relative weight for entries with the same priority. Larger weights SHOULD be given a proportionately higher probability of being selected. The range of this number is 0-65535.</p> <h3>target</h3>
<pre>        $target = $rr-&gt;target;
        $rr-&gt;target( $target );
</pre>
<p>The URI of the target. Resolution of the URI is according to the definitions for the Scheme of the URI.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2015 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC7553 &lt;https://iana.org/go/rfc7553&gt;</p>
