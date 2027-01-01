---
title: "Net::DNS::RR(3)"
name: "net-dns-rr"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr/"
description: "Net::DNS::RR – DNS resource record base class"
---

<p>Net::DNS::RR – DNS resource record base class</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('example.com IN AAAA 2001:DB8::1');
        $rr = Net::DNS::RR-&gt;new(
                        owner   =&gt; 'example.com',
                        type    =&gt; 'AAAA',
                        address =&gt; '2001:DB8::1'
                        );</code></pre><h2>DESCRIPTION</h2>
<p>Net::DNS::RR is the base class for DNS Resource Record (RR) objects. See also the manual pages for each specific RR type.</p> <h2>METHODS</h2>
<p><b>WARNING!!!</b> Do not assume the RR objects you receive from a query are of a particular type. You must always check the object type before calling any of its methods. If you call an unknown method, you will get an error message and execution will be terminated.</p> <h3>new (from string)</h3>
<pre>        $aaaa   = Net::DNS::RR-&gt;new('host.example.com. 86400 AAAA 2001:DB8::1');
        $mx     = Net::DNS::RR-&gt;new('example.com. 7200 MX 10 mailhost.example.com.');
        $cname  = Net::DNS::RR-&gt;new('www.example.com 300 IN CNAME host.example.com');
        $txt    = Net::DNS::RR-&gt;new('txt.example.com 3600 HS TXT &quot;text data&quot;');
</pre>
<p>Returns an object of the appropriate RR type, or a Net::DNS::RR object if the type is not implemented. The attribute values are extracted from the string passed by the user. The syntax of the argument string follows the RFC1035 specification for zone files, and is compatible with the result returned by the string method.</p>
<p>The owner and RR type are required; all other information is optional. Omitting the optional fields is useful for creating the empty RDATA sections required for certain dynamic update operations. See the Net::DNS::Update manual page for additional examples.</p>
<p>All names are interpreted as fully qualified domain names. The trailing dot (.) is optional.</p> <h3>new (from hash)</h3>
<pre>        $rr = Net::DNS::RR-&gt;new(%hash);
        $rr = Net::DNS::RR-&gt;new(
                        owner   =&gt; 'host.example.com',
                        ttl     =&gt; 86400,
                        class   =&gt; 'IN',
                        type    =&gt; 'AAAA',
                        address =&gt; '2001:DB8::1'
                        );
        
        $rr = Net::DNS::RR-&gt;new(
                        owner   =&gt; 'txt.example.com',
                        type    =&gt; 'TXT',
                        txtdata =&gt; [ 'one', 'two' ]
                        );
</pre>
<p>Returns an object of the appropriate RR type, or a Net::DNS::RR object if the type is not implemented. Consult the relevant manual pages for the usage of type specific attributes.</p>
<p>The owner and RR type are required; all other information is optional. Omitting optional attributes is useful for creating the empty RDATA sections required for certain dynamic update operations.</p> <h3>decode</h3>
<pre>        ( $rr, $next ) = Net::DNS::RR-&gt;decode( \$data, $offset, @opaque );
</pre>
<p>Decodes a DNS resource record at the specified location within a DNS packet.</p>
<p>The argument list consists of a reference to the buffer containing the packet data and offset indicating where resource record begins. Any remaining arguments are passed as opaque data to subordinate decoders and do not form part of the published interface.</p>
<p>Returns a &quot;Net::DNS::RR&quot; object and the offset of the next record in the packet.</p>
<p>An exception is raised if the data buffer contains insufficient or corrupt data.</p> <h3>encode</h3>
<pre>        $data = $rr-&gt;encode( $offset, @opaque );
</pre>
<p>Returns the &quot;Net::DNS::RR&quot; in binary format suitable for inclusion in a DNS packet buffer.</p>
<p>The offset indicates the intended location within the packet data where the &quot;Net::DNS::RR&quot; is to be stored.</p>
<p>Any remaining arguments are opaque data which are passed intact to subordinate encoders.</p> <h3>canonical</h3>
<pre>        $data = $rr-&gt;canonical;
</pre>
<p>Returns the &quot;Net::DNS::RR&quot; in canonical binary format suitable for DNSSEC signature validation.</p>
<p>The absence of the associative array argument signals to subordinate encoders that the canonical uncompressed form of embedded domain names is to be used.</p> <h3>print</h3>
<pre>        $rr-&gt;print;
</pre>
<p>Prints the resource record to the currently selected output filehandle. Calls the string method to get the formatted RR representation.</p> <h3>string</h3>
<pre>        print $rr-&gt;string, &quot;\n&quot;;
</pre>
<p>Returns a string representation of the RR using the master file format mandated by RFC1035. All domain names are fully qualified with trailing dot. This differs from RR attribute methods, which omit the trailing dot.</p> <h3>plain</h3>
<pre>        $plain = $rr-&gt;plain;
</pre>
<p>Returns a simplified single-line representation of the RR. This facilitates interaction with programs like nsupdate which have rudimentary parsers.</p> <h3>token</h3>
<pre>        @token = $rr-&gt;token;
</pre>
<p>Returns a token list representation of the RR zone file string.</p> <h3>generic</h3>
<pre>        $generic = $rr-&gt;generic;
</pre>
<p>Returns the generic RR representation defined in RFC3597. This facilitates creation of zone files containing RRs unrecognised by outdated nameservers and provisioning software.</p> <h3>owner name</h3>
<pre>        $name = $rr-&gt;owner;
</pre>
<p>Returns the owner name of the record.</p> <h3>type</h3>
<pre>        $type = $rr-&gt;type;
</pre>
<p>Returns the record type.</p> <h3>class</h3>
<pre>        $class = $rr-&gt;class;
</pre>
<p>Resource record class.</p> <h3>ttl</h3>
<pre>        $ttl = $rr-&gt;ttl;
        $ttl = $rr-&gt;ttl(3600);
</pre>
<p>Resource record time to live in seconds.</p> <h3>rdata</h3>
<pre>        $rr = Net::DNS::RR-&gt;new( type =&gt; NULL, rdata =&gt; 'arbitrary' );
</pre>
<p>Resource record data section when viewed as opaque octets.</p> <h3>rdstring</h3>
<pre>        $rdstring = $rr-&gt;rdstring;
</pre>
<p>Returns a string representation of the RR-specific data.</p> <h3>rdlength</h3>
<pre>        $rdlength = $rr-&gt;rdlength;
</pre>
<p>Returns the uncompressed length of the encoded RR-specific data.</p> <h2>Sorting of RR arrays</h2>
<p>Sorting of RR arrays is done by <b>Net::DNS::rrsort()</b>, see documentation for Net::DNS. This package provides class methods to set the comparator function used for a particular RR based on its attributes.</p> <h3>set_rrsort_func</h3>
<pre>        my $function = sub {    ## numerically ascending order
                $Net::DNS::a-&gt;{'preference'} &lt;=&gt; $Net::DNS::b-&gt;{'preference'};
                };
        Net::DNS::RR::MX-&gt;set_rrsort_func( 'preference', $function );
        Net::DNS::RR::MX-&gt;set_rrsort_func( 'default_sort', $function );
</pre>
<p><b>set_rrsort_func()</b> must be called as a class method. The first argument is the attribute name on which the sorting is to take place. If you specify &quot;default_sort&quot; then that is the sort algorithm that will be used when <b>get_rrsort_func()</b> is called without an RR attribute as argument.</p>
<p>The second argument is a reference to a comparator function that uses the global variables $a and $b in the Net::DNS package. During sorting, the variables $a and $b will contain references to objects of the class whose <b>set_rrsort_func()</b> was called. The above sorting function will only be applied to Net::DNS::RR::MX objects.</p>
<p>The above example is the sorting function implemented in MX.</p> <h3>get_rrsort_func</h3>
<pre>        $function = Net::DNS::RR::MX-&gt;get_rrsort_func('preference');
        $function = Net::DNS::RR::MX-&gt;get_rrsort_func();
</pre>
<p><b>get_rrsort_func()</b> returns a reference to the comparator function.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997-2001 Michael Fuhr.</p>
<p>Portions Copyright (c)2002,2003 Chris Reinhardt.</p>
<p>Portions Copyright (c)2005-2007 Olaf Kolkman.</p>
<p>Portions Copyright (c)2007,2012 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::Question Net::DNS::Packet Net::DNS::Update RFC1035(4.1.3) &lt;https://iana.org/go/rfc1035#section-4.1.3&gt; RFC3597 &lt;https://iana.org/go/rfc3597&gt;</p>
