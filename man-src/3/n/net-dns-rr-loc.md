---
title: "Net::DNS::RR::LOC(3)"
name: "net-dns-rr-loc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-loc/"
description: "Net::DNS::RR::LOC – DNS LOC resource record"
---

<p>Net::DNS::RR::LOC – DNS LOC resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name LOC latitude longitude altitude size hp vp');</code></pre><h2>DESCRIPTION</h2>
<p>DNS geographical location (LOC) resource records.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>latitude</h3>
<pre>        $latitude = $rr-&gt;latitude;
        ($deg, $min, $sec, $ns ) = $rr-&gt;latitude;
        $rr-&gt;latitude( 42.357990 );
        $rr-&gt;latitude( 42, 21, 28.764, 'N' );
        $rr-&gt;latitude( '42 21 28.764 N' );
</pre>
<p>When invoked in scalar context, latitude is returned in degrees, a negative ordinate being south of the equator.</p>
<p>When invoked in list context, latitude is returned as a list of separate degree, minute, and second values followed by N or S as appropriate.</p>
<p>Optional replacement values may be represented as single value, list or formatted string. Trailing zero values are optional.</p> <h3>longitude</h3>
<pre>        $longitude = $rr-&gt;longitude;
        ($deg, $min, $sec, $ew ) = $rr-&gt;longitude;
        $rr-&gt;longitude( -71.014338 );
        $rr-&gt;longitude( 71, 0, 51.617, 'W' );
        $rr-&gt;longitude( '71 0 51.617 W' );
</pre>
<p>When invoked in scalar context, longitude is returned in degrees, a negative ordinate being west of the prime meridian.</p>
<p>When invoked in list context, longitude is returned as a list of separate degree, minute, and second values followed by E or W as appropriate.</p> <h3>altitude</h3>
<pre>        $altitude = $rr-&gt;altitude;
</pre>
<p>Represents altitude, in metres, relative to the WGS 84 reference spheroid used by GPS.</p> <h3>size</h3>
<pre>        $size = $rr-&gt;size;
</pre>
<p>Represents the diameter, in metres, of a sphere enclosing the described entity.</p> <h3>hp</h3>
<pre>        $hp = $rr-&gt;hp;
</pre>
<p>Represents the horizontal precision of the data expressed as the diameter, in metres, of the circle of error.</p> <h3>vp</h3>
<pre>        $vp = $rr-&gt;vp;
</pre>
<p>Represents the vertical precision of the data expressed as the total spread, in metres, of the distribution of possible values.</p> <h3>latlon</h3>
<pre>        ($lat, $lon) = $rr-&gt;latlon;
        $rr-&gt;latlon($lat, $lon);
</pre>
<p>Representation of the latitude and longitude coordinate pair as signed floating-point degrees.</p> <h3>version</h3>
<pre>        $version = $rr-&gt;version;
</pre>
<p>Version of LOC protocol.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)1997 Michael Fuhr.</p>
<p>Portions Copyright (c)2011 Dick Franks.</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC1876 &lt;https://iana.org/go/rfc1876&gt;</p>
