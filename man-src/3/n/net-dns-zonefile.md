---
title: "Net::DNS::ZoneFile(3)"
name: "net-dns-zonefile"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-zonefile/"
description: "Net::DNS::ZoneFile – DNS zone file"
---

<p>Net::DNS::ZoneFile – DNS zone file</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS::ZoneFile;
        $zonefile = Net::DNS::ZoneFile-&gt;new( 'named.example' );
        while ( $rr = $zonefile-&gt;read ) {
                $rr-&gt;print;
        }
        @zone = $zonefile-&gt;read;</code></pre><h2>DESCRIPTION</h2>
<p>Each Net::DNS::ZoneFile object instance represents a zone file together with any subordinate files introduced by the $INCLUDE directive. Zone file syntax is defined by RFC1035.</p>
<p>A program may have multiple zone file objects, each maintaining its own independent parser state information.</p>
<p>The parser supports both the $TTL directive defined by RFC2308 and the BIND $GENERATE syntax extension.</p>
<p>All RRs in a zone file must have the same class, which may be specified for the first RR encountered and is then propagated automatically to all subsequent records.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        $zonefile = Net::DNS::ZoneFile-&gt;new( 'filename', ['example.com'] );
        $handle   = IO::File-&gt;new( 'filename', '&lt;:encoding(ISO8859-7)' );
        $zonefile = Net::DNS::ZoneFile-&gt;new( $handle, ['example.com'] );
</pre>
<p>The <b>new()</b> constructor returns a Net::DNS::ZoneFile object which represents the zone file specified in the argument list.</p>
<p>The specified file or file handle is open for reading and closed when exhausted or all references to the ZoneFile object cease to exist.</p>
<p>The optional second argument specifies $ORIGIN for the zone file.</p>
<p>Zone files are presumed to be UTF-8 encoded where that is supported.</p>
<p>Alternative character encodings may be specified indirectly by creating a file handle with the desired encoding layer, which is then passed as an argument to <b>new()</b>. The specified encoding is propagated to files introduced by $INCLUDE directives.</p> <h3>read</h3>
<pre>        $rr = $zonefile-&gt;read;
        @rr = $zonefile-&gt;read;
</pre>
<p>When invoked in scalar context, <b>read()</b> returns a Net::DNS::RR object representing the next resource record encountered in the zone file, or undefined if end of data has been reached.</p>
<p>When invoked in list context, <b>read()</b> returns the list of Net::DNS::RR objects in the order that they appear in the zone file.</p>
<p>Comments and blank lines are silently disregarded.</p>
<p>$INCLUDE, $ORIGIN, $TTL and $GENERATE directives are processed transparently.</p> <h3>name</h3>
<pre>        $filename = $zonefile-&gt;name;
</pre>
<p>Returns the name of the current zone file. Embedded $INCLUDE directives will cause this to differ from the filename argument supplied when the object was created.</p> <h3>line</h3>
<pre>        $line = $zonefile-&gt;line;
</pre>
<p>Returns the number of the last line read from the current zone file.</p> <h3>origin</h3>
<pre>        $origin = $zonefile-&gt;origin;
</pre>
<p>Returns the fully qualified name of the current origin within the zone file.</p> <h3>ttl</h3>
<pre>        $ttl = $zonefile-&gt;ttl;
</pre>
<p>Returns the default TTL as specified by the $TTL directive.</p> <h2>COMPATIBILITY WITH Net::DNS::ZoneFile 1.04</h2>
<p>Applications which depended on the defunct Net::DNS::ZoneFile 1.04 CPAN distribution will continue to operate with minimal change using the compatibility interface described below. New application code should use the object-oriented interface.</p>

<pre>        use Net::DNS::ZoneFile;
        $listref = Net::DNS::ZoneFile-&gt;read( $filename );
        $listref = Net::DNS::ZoneFile-&gt;read( $filename, $include_dir );
        $listref = Net::DNS::ZoneFile-&gt;readfh( $filehandle );
        $listref = Net::DNS::ZoneFile-&gt;readfh( $filehandle, $include_dir );
        $listref = Net::DNS::ZoneFile-&gt;parse( $string );
        $listref = Net::DNS::ZoneFile-&gt;parse( $string, $include_dir );
        $listref = Net::DNS::ZoneFile-&gt;parse( \$string );
        $listref = Net::DNS::ZoneFile-&gt;parse( \$string, $include_dir );
        $_-&gt;print for @$listref;
</pre>
<p>The optional second argument specifies the default path for filenames. The current working directory is used by default.</p>
<p>Although not available in the original implementation, the RR list can be obtained directly by calling any of these methods in list context.</p>

<pre>        @rr = Net::DNS::ZoneFile-&gt;read( $filename, $include_dir );
</pre>
<p>The partial result is returned if an error is encountered by the parser.</p> <h3>read</h3>
<pre>        $listref = Net::DNS::ZoneFile-&gt;read( $filename );
        $listref = Net::DNS::ZoneFile-&gt;read( $filename, $include_dir );
</pre>
<p><b>read()</b> parses the contents of the specified file and returns a reference to the list of Net::DNS::RR objects. The return value is undefined if an error is encountered by the parser.</p> <h3>readfh</h3>
<pre>        $listref = Net::DNS::ZoneFile-&gt;readfh( $filehandle );
        $listref = Net::DNS::ZoneFile-&gt;readfh( $filehandle, $include_dir );
</pre>
<p><b>readfh()</b> parses data from the specified file handle and returns a reference to the list of Net::DNS::RR objects. The return value is undefined if an error is encountered by the parser.</p> <h3>parse</h3>
<pre>        $listref = Net::DNS::ZoneFile-&gt;parse( $string );
        $listref = Net::DNS::ZoneFile-&gt;parse( $string, $include_dir );
        $listref = Net::DNS::ZoneFile-&gt;parse( \$string );
        $listref = Net::DNS::ZoneFile-&gt;parse( \$string, $include_dir );
</pre>
<p><b>parse()</b> interprets the text in the argument string and returns a reference to the list of Net::DNS::RR objects. The return value is undefined if an error is encountered by the parser.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This package is designed as an improved and compatible replacement for Net::DNS::ZoneFile 1.04 which was created by Luis Munoz in 2002 as a separate CPAN module.</p>
<p>The present implementation is the result of an agreement to merge our two different approaches into one package integrated into Net::DNS. The contribution of Luis Munoz is gratefully acknowledged.</p>
<p>Thanks are also due to Willem Toorop for his constructive criticism of the initial version and invaluable assistance during testing.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2011-2012 Dick Franks.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR RFC1035(5.1) &lt;https://iana.org/go/rfc1035/section-5.1&gt; <b>RFC2308</b>(4) &lt;https://iana.org/go/rfc2308/section-4&gt;</p>
<p>BIND Administrator Reference Manual &lt;https://bind9.readthedocs.io/en/latest/&gt;</p>
