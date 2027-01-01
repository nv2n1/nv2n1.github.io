---
title: "Net::DNS::RR::TXT(3)"
name: "net-dns-rr-txt"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-txt/"
description: "Net::DNS::RR::TXT – DNS TXT resource record"
---

<p>Net::DNS::RR::TXT – DNS TXT resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new( 'name TXT      txtdata ...' );
        $rr = Net::DNS::RR-&gt;new(
                        name    =&gt; 'name',
                        type    =&gt; 'TXT',
                        txtdata =&gt; 'single text string'
                        );
        $rr = Net::DNS::RR-&gt;new(
                        name    =&gt; 'name',
                        type    =&gt; 'TXT',
                        txtdata =&gt; [ 'multiple', 'strings', ... ]
                        );
        use utf8;
        $rr = Net::DNS::RR-&gt;new( 'jp TXT        古池や　蛙飛込む　水の音' );</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS Text (TXT) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>txtdata</h3>
<pre>        $string = $rr-&gt;txtdata;
        @list   = $rr-&gt;txtdata;
        $rr-&gt;txtdata( @list );
</pre>
<p>When invoked in scalar context, <b>txtdata()</b> returns a concatenation of the descriptive text elements each separated by a single space character.</p>
<p>In a list context, <b>txtdata()</b> returns a list of the text elements.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2011 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC1035(3.3.14) &lt;https://iana.org/go/rfc1035#section-3.3.14&gt; RFC3629 &lt;https://iana.org/go/rfc3629&gt;</p>
