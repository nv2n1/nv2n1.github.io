---
title: "Net::DNS::RR::SIG(3)"
name: "net-dns-rr-sig"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-sig/"
description: "Net::DNS::RR::SIG – DNS SIG resource record"
---

<p>Net::DNS::RR::SIG – DNS SIG resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name SIG typecovered algorithm labels
                                orgttl sigexpiration siginception
                                keytag signame signature');
        use Net::DNS::SEC;
        $sigrr = Net::DNS::RR::SIG-&gt;create(
                                $string, $keypath,
                                sigval =&gt; 10    # minutes
                                );
        $sigrr-&gt;verify( $string, $keyrr ) || die $sigrr-&gt;vrfyerrstr;
        $sigrr-&gt;verify( $packet, $keyrr ) || die $sigrr-&gt;vrfyerrstr;</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS digital signature (SIG) resource records.</p>
<p>In addition to the regular methods inherited from Net::DNS::RR the class contains a method to sign packets and scalar data strings using private keys (create) and a method for verifying signatures.</p>
<p>The SIG RR is an implementation of RFC2931. See Net::DNS::RR::RRSIG for an implementation of RFC4034.</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>algorithm</h3>
<pre>        $algorithm = $rr-&gt;algorithm;
</pre>
<p>The algorithm number field identifies the cryptographic algorithm used to create the signature.</p>
<p><b>algorithm()</b> may also be invoked as a class method or simple function to perform mnemonic and numeric code translation.</p> <h3>sigexpiration and siginception times</h3> <h3>sigex sigin sigval</h3>
<pre>        $expiration = $rr-&gt;sigexpiration;
        $expiration = $rr-&gt;sigexpiration( $value );
        $inception = $rr-&gt;siginception;
        $inception = $rr-&gt;siginception( $value );
</pre>
<p>The signature expiration and inception fields specify a validity time interval for the signature.</p>
<p>The value may be specified by a string with format 'yyyymmddhhmmss' or a Perl <b>time()</b> value.</p>
<p>Return values are dual-valued, providing either a string value or numerical Perl <b>time()</b> value.</p> <h3>keytag</h3>
<pre>        $keytag = $rr-&gt;keytag;
        $rr-&gt;keytag( $keytag );
</pre>
<p>The keytag field contains the key tag value of the KEY RR that validates this signature.</p> <h3>signame</h3>
<pre>        $signame = $rr-&gt;signame;
        $rr-&gt;signame( $signame );
</pre>
<p>The signer name field value identifies the owner name of the KEY RR that a validator is supposed to use to validate this signature.</p> <h3>signature</h3> <h3>sig</h3>
<pre>        $sig = $rr-&gt;sig;
        $rr-&gt;sig( $sig );
</pre>
<p>The Signature field contains the cryptographic signature that covers the SIG RDATA (excluding the Signature field) and the subject data.</p> <h3>sigbin</h3>
<pre>        $sigbin = $rr-&gt;sigbin;
        $rr-&gt;sigbin( $sigbin );
</pre>
<p>Binary representation of the cryptographic signature.</p> <h3>create</h3>
<p>Create a signature over scalar data.</p>

<pre>        use Net::DNS::SEC;
        $keypath = '/home/olaf/keys/Kbla.foo.+001+60114.private';
        $sigrr = Net::DNS::RR::SIG-&gt;create( $data, $keypath );
        $sigrr = Net::DNS::RR::SIG-&gt;create(
                                $data, $keypath,
                                sigval =&gt; 10
                                );
        $sigrr-&gt;print;
        # Alternatively use Net::DNS::SEC::Private 
        $private = Net::DNS::SEC::Private-&gt;new($keypath);
        $sigrr= Net::DNS::RR::SIG-&gt;create( $data, $private );
</pre>
<p><b>create()</b> is an alternative constructor for a SIG RR object.</p>
<p>This method returns a SIG with the signature over the data made with the private key stored in the key file.</p>
<p>The first argument is a scalar that contains the data to be signed.</p>
<p>The second argument is a string which specifies the path to a file containing the private key as generated using dnssec-keygen, a program that comes with the ISC BIND distribution.</p>
<p>The optional remaining arguments consist of ( name =&gt; value ) pairs as follows:</p>

<pre>        sigin  =&gt; 20251201010101,       # signature inception
        sigex  =&gt; 20251201011101,       # signature expiration
        sigval =&gt; 10,                   # validity window (minutes)
</pre>
<p>The sigin and sigex values may be specified as Perl time values or as a string with the format 'yyyymmddhhmmss'. The default for sigin is the time of signing.</p>
<p>The sigval argument specifies the signature validity window in minutes ( sigex = sigin + sigval ).</p>
<p>By default the signature is valid for 10 minutes.</p> <h3>verify</h3>
<pre>        $verify = $sigrr-&gt;verify( $data, $keyrr );
        $verify = $sigrr-&gt;verify( $data, [$keyrr, $keyrr2, $keyrr3] );
</pre>
<p>The <b>verify()</b> method performs SIG0 verification of the specified data against the signature contained in the $sigrr object itself using the public key in $keyrr.</p>
<p>If a reference to a Net::DNS::Packet is supplied, the method performs a SIG0 verification on the packet data.</p>
<p>The second argument can either be a Net::DNS::RR::KEYRR object or a reference to an array of such objects. Verification will return successful as soon as one of the keys in the array leads to positive validation.</p>
<p>Returns false on error and sets $sig-&gt;vrfyerrstr</p> <h3>vrfyerrstr</h3>
<pre>        $sig0 = $packet-&gt;sigrr || die 'not signed';
        print $sig0-&gt;vrfyerrstr unless $sig0-&gt;verify( $packet, $keyrr );
        $sigrr-&gt;verify( $packet, $keyrr ) || die $sigrr-&gt;vrfyerrstr;
</pre> <h2>KEY GENERATION</h2>
<p>Private key files and corresponding public DNSKEY records are most conveniently generated using dnssec-keygen, a program that comes with the ISC BIND distribution.</p>

<pre>        dnssec-keygen -a 10 -b 2048 rsa.example.
        dnssec-keygen -a 13 -f ksk  ecdsa.example.
        dnssec-keygen -a 13         ecdsa.example.
</pre>
<p>Do not change the name of the private key file. The create method uses the filename as generated by dnssec-keygen to determine the keyowner, algorithm, and the keyid (keytag).</p> <h2>REMARKS</h2>
<p>The code is not optimised for speed.</p>
<p>If this code is still around in 2100 (not a leap year) you will need to check for proper handling of times after 28th February.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Although their original code may have disappeared following redesign of Net::DNS, Net::DNS::SEC and the OpenSSL API, the following individual contributors deserve to be recognised for their significant influence on the development of the SIG package.</p>
<p>Andy Vaskys (Network Associates Laboratories) supplied code for RSA.</p>
<p>T.J. Mather provided support for the DSA algorithm.</p>
<p>Dick Franks added support for elliptic curve and Edwards curve algorithms.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2001-2005 RIPE NCC, Olaf M. Kolkman</p>
<p>Copyright (c)2007-2008 NLnet Labs, Olaf M. Kolkman</p>
<p>Portions Copyright (c)2014 Dick Franks</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR Net::DNS::SEC <b>RFC2535</b>(4) &lt;https://iana.org/go/rfc2535#section-4&gt; RFC2936 &lt;https://iana.org/go/rfc2936&gt; RFC2931 &lt;https://iana.org/go/rfc2931&gt; RFC3110 &lt;https://iana.org/go/rfc3110&gt; RFC4034 &lt;https://iana.org/go/rfc4034&gt;</p>
<p>Algorithm Numbers &lt;https://iana.org/assignments/dns-sec-alg-numbers&gt;</p>
<p>BIND Administrator Reference Manual &lt;https://bind9.readthedocs.io/en/latest/&gt;</p>
