---
title: "Net::DNS::RR::OPT(3)"
name: "net-dns-rr-opt"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-opt/"
description: "Net::DNS::RR::OPT – DNS OPT resource record"
---

<p>Net::DNS::RR::OPT – DNS OPT resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        my $packet = Net::DNS::Packet-&gt;new( ... );
        $packet-&gt;header-&gt;do(1);         # extended header flag 
        $packet-&gt;edns-&gt;UDPsize(1232);   # UDP payload size
        $packet-&gt;edns-&gt;option( 'NSID' =&gt; {'OPTION-DATA' =&gt; 'rawbytes'} );
        $packet-&gt;edns-&gt;option( 'DAU'  =&gt; [8, 10, 13, 14, 15, 16] );
        $packet-&gt;edns-&gt;option( 'TCP-KEEPALIVE' =&gt; 200 );
        $packet-&gt;edns-&gt;option( 'EXTENDED-ERROR' =&gt; {'INFO-CODE' =&gt; 123} );
        $packet-&gt;edns-&gt;option( '65023' =&gt; {'BASE16' =&gt; '076578616d706c6500'} );
        $packet-&gt;edns-&gt;print;
        ;; {    "EDNS-VERSION": 0,
        ;;      "FLAGS":        32768,
        ;;      "RCODE":        0,
        ;;      "UDPSIZE":      1232,
        ;;      "OPTIONS":      [
        ;;              {"NSID": "7261776279746573"},
        ;;              {"DAU": [ 8, 10, 13, 14, 15, 16 ]},
        ;;              {"TCP-KEEPALIVE": {"TIMEOUT": 200}},
        ;;              {"EXTENDED-ERROR": {"INFO-CODE": 123, "EXTRA-TEXT": ""}},
        ;;              {"65023": {"BASE16": "076578616d706c6500"}} ]
        ;;      }</code></pre><h2>DESCRIPTION</h2>
<p>EDNS OPT pseudo resource record.</p>
<p>The OPT record supports EDNS protocol extensions and is not intended to be created, accessed or modified directly by user applications.</p>
<p>All EDNS features are performed indirectly by operations on the objects returned by the $packet-&gt;header and $packet-&gt;edns creator methods. The underlying mechanisms are, or should be, entirely hidden from the user.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>version</h3>
<pre>        $version = $packet-&gt;edns-&gt;version;
</pre>
<p>The version of EDNS supported by this OPT record.</p> <h3>UDPsize</h3>
<pre>        $size = $packet-&gt;edns-&gt;UDPsize;
        $packet-&gt;edns-&gt;UDPsize($size);
</pre>
<p><b>UDPsize()</b> advertises the maximum size (octets) of UDP packet that can be reassembled in the network stack of the originating host.</p> <h3>rcode</h3>
<pre>        $extended_rcode = $packet-&gt;header-&gt;rcode;
</pre>
<p>The 12 bit extended RCODE. The most significant 8 bits are obtained from the OPT record. The least significant 4 bits reside in the packet header.</p> <h3>flags</h3>
<pre>        $do = $packet-&gt;header-&gt;do;
        $packet-&gt;header-&gt;do(1);
        $edns_flags = $packet-&gt;edns-&gt;flags;
</pre>
<p>16 bit field containing EDNS extended header flags.</p> <h3>options</h3>
<pre>        my @options = $packet-&gt;edns-&gt;options;
</pre>
<p>When called in a list context, <b>options()</b> returns a list of option codes found in the OPT record.</p> <h3>option</h3>
<pre>        my $octets = $packet-&gt;edns-&gt;option('COOKIE');
        my $base16 = unpack 'H*', $octets;
</pre>
<p>When called in a scalar context with a single argument, <b>option()</b> returns the value of the specified option as an uninterpreted octet string. The method returns undef if the option is absent.</p>

<pre>        $packet-&gt;edns-&gt;option( 'COOKIE' =&gt; {'OPTION-DATA' =&gt; $octets} );
        $packet-&gt;edns-&gt;option( '10'     =&gt; {'BASE16' =&gt; $base16} );
</pre>
<p>An option can be added or replaced by providing the (name,value) pair. The option is deleted if the value is undefined.</p>

<pre>        my ($structure) = $packet-&gt;edns-&gt;option(&quot;DAU&quot;);
        my $array       = $$structure{&quot;DAU&quot;};
        my @algorithms  = @$array;
        my ($structure) = $packet-&gt;edns-&gt;option(15);
        my $table       = $$structure{&quot;EXTENDED-ERROR&quot;};
        my $info_code   = $$table{'INFO-CODE'};
        my $extra_text  = $$table{'EXTRA-TEXT'};
</pre>
<p>When called in a list context with a single argument, <b>option()</b> returns a structured representation of the specified option.</p>
<p>Similar forms of array or hash syntax may be used to construct the option value:</p>

<pre>        $packet-&gt;edns-&gt;option( 'DAU' =&gt; [8, 10, 13, 14, 15, 16] );
        $packet-&gt;edns-&gt;option( 'EXTENDED-ERROR' =&gt; {
                                        'INFO-CODE'  =&gt; 123,
                                        'EXTRA-TEXT' =&gt; &quot;&quot;
                                        } );
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c)2001,2002 RIPE NCC. Author Olaf M. Kolkman.</p>
<p>Portions Copyright (c)2012,2017-2024 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC6891 &lt;https://iana.org/go/rfc6891&gt; RFC3225 &lt;https://iana.org/go/rfc3225&gt;</p>
