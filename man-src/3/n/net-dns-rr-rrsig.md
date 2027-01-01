---
title: "Net::DNS::RR::RRSIG(3)"
name: "net-dns-rr-rrsig"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-rr-rrsig/"
description: "Net::DNS::RR::RRSIG – DNS RRSIG resource record"
---

<p>Net::DNS::RR::RRSIG – DNS RRSIG resource record</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS;
        $rr = Net::DNS::RR-&gt;new('name RRSIG typecovered algorithm labels
                                orgttl sigexpiration siginception
                                keytag signame signature');
        use Net::DNS::SEC;
        $sigrr = Net::DNS::RR::RRSIG-&gt;create(
                                \@rrset, $keypath,
                                sigex =&gt; 20251230010101,
                                sigin =&gt; 20251201010101
                                );
        $sigrr-&gt;verify( \@rrset, $keyrr ) || die $sigrr-&gt;vrfyerrstr;</code></pre><h2>DESCRIPTION</h2>
<p>Class for DNS digital signature (RRSIG) resource records.</p>
<p>In addition to the regular methods inherited from Net::DNS::RR the class contains a method to sign RRsets using private keys (create) and a method for verifying signatures over RRsets (verify).</p>
<p>The RRSIG RR is an implementation of RFC4034. See Net::DNS::RR::SIG for an implementation of SIG0 (RFC2931).</p> <h2>METHODS</h2>
<p>The available methods are those inherited from the base class augmented by the type-specific methods defined in this package.</p>
<p>Use of undocumented package features or direct access to internal data structures is discouraged and could result in program termination or other unpredictable behaviour.</p> <h3>typecovered</h3>
<pre>        $typecovered = $rr-&gt;typecovered;
</pre>
<p>The typecovered field identifies the type of the RRset that is covered by this RRSIG record.</p> <h3>algorithm</h3>
<pre>        $algorithm = $rr-&gt;algorithm;
</pre>
<p>The algorithm number field identifies the cryptographic algorithm used to create the signature.</p>
<p><b>algorithm()</b> may also be invoked as a class method or simple function to perform mnemonic and numeric code translation.</p> <h3>labels</h3>
<pre>        $labels = $rr-&gt;labels;
        $rr-&gt;labels( $labels );
</pre>
<p>The labels field specifies the number of labels in the original RRSIG RR owner name.</p> <h3>orgttl</h3>
<pre>        $orgttl = $rr-&gt;orgttl;
        $rr-&gt;orgttl( $orgttl );
</pre>
<p>The original TTL field specifies the TTL of the covered RRset as it appears in the authoritative zone.</p> <h3>sigexpiration and siginception times</h3> <h3>sigex sigin sigval</h3>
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
<p>The keytag field contains the key tag value of the DNSKEY RR that validates this signature.</p> <h3>signame</h3>
<pre>        $signame = $rr-&gt;signame;
        $rr-&gt;signame( $signame );
</pre>
<p>The signer name field value identifies the owner name of the DNSKEY RR that a validator is supposed to use to validate this signature.</p> <h3>signature</h3> <h3>sig</h3>
<pre>        $sig = $rr-&gt;sig;
        $rr-&gt;sig( $sig );
</pre>
<p>The Signature field contains the cryptographic signature that covers the RRSIG RDATA (excluding the Signature field) and the RRset specified by the RRSIG owner name, RRSIG class, and RRSIG type covered fields.</p> <h3>sigbin</h3>
<pre>        $sigbin = $rr-&gt;sigbin;
        $rr-&gt;sigbin( $sigbin );
</pre>
<p>Binary representation of the cryptographic signature.</p> <h3>create</h3>
<p>Create a signature over a RR set.</p>

<pre>        use Net::DNS::SEC;
        $keypath = '/home/olaf/keys/Kbla.foo.+001+60114.private';
        $sigrr = Net::DNS::RR::RRSIG-&gt;create( \@rrsetref, $keypath );
        $sigrr = Net::DNS::RR::RRSIG-&gt;create(
                                \@rrsetref, $keypath,
                                sigex =&gt; 20251230010101,
                                sigin =&gt; 20251201010101
                                );
        $sigrr-&gt;print;
        # Alternatively use Net::DNS::SEC::Private 
        $private = Net::DNS::SEC::Private-&gt;new($keypath);
        $sigrr= Net::DNS::RR::RRSIG-&gt;create( \@rrsetref, $private );
</pre>
<p><b>create()</b> is an alternative constructor for a RRSIG RR object.</p>
<p>This method returns an RRSIG with the signature over the subject rrset (an array of RRs) made with the private key stored in the key file.</p>
<p>The first argument is a reference to an array that contains the RRset that needs to be signed.</p>
<p>The second argument is a string which specifies the path to a file containing the private key as generated by dnssec-keygen.</p>
<p>The optional remaining arguments consist of ( name =&gt; value ) pairs as follows:</p>

<pre>        sigex   =&gt; 20251230010101,      # signature expiration
        sigin   =&gt; 20251201010101,      # signature inception
        sigval  =&gt; 30,                  # validity window (days)
        ttl     =&gt; 3600
</pre>
<p>The sigin and sigex values may be specified as Perl time values or as a string with the format 'yyyymmddhhmmss'. The default for sigin is the time of signing.</p>
<p>The sigval argument specifies the signature validity window in days ( sigex = sigin + sigval ).</p>
<p>By default the signature is valid for 30 days.</p>
<p>By default the TTL matches the RRset that is presented for signing.</p> <h3>verify</h3>
<pre>        $verify = $sigrr-&gt;verify( $rrsetref, $keyrr );
        $verify = $sigrr-&gt;verify( $rrsetref, [$keyrr, $keyrr2, $keyrr3] );
</pre>
<p>$rrsetref contains a reference to an array of RR objects and the method verifies the RRset against the signature contained in the $sigrr object itself using the public key in $keyrr.</p>
<p>The second argument can either be a Net::DNS::RR::KEYRR object or a reference to an array of such objects. Verification will return successful as soon as one of the keys in the array leads to positive validation.</p>
<p>Returns 0 on error and sets $sig-&gt;vrfyerrstr</p> <h3>vrfyerrstr</h3>
<pre>        $verify = $sigrr-&gt;verify( $rrsetref, $keyrr );
        print $sigrr-&gt;vrfyerrstr unless $verify;
        $sigrr-&gt;verify( $rrsetref, $keyrr ) || die $sigrr-&gt;vrfyerrstr;
</pre> <h2>KEY GENERATION</h2>
<p>Private key files and corresponding public DNSKEY records are most conveniently generated using dnssec-keygen, a program that comes with the ISC BIND distribution.</p>

<pre>        dnssec-keygen -a 10 -b 2048 rsa.example.
        dnssec-keygen -a 13 -f ksk ecdsa.example.
        dnssec-keygen -a 13        ecdsa.example.
</pre>
<p>Do not change the name of the private key file. The create method uses the filename as generated by dnssec-keygen to determine the keyowner, algorithm, and the keyid (keytag).</p> <h2>REMARKS</h2>
<p>The code is not optimised for speed. It is probably not suitable to be used for signing large zones.</p>
<p>If this code is still around in 2100 (not a leap year) you will need to check for proper handling of times after 28th February.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Although their original code may have disappeared following redesign of Net::DNS, Net::DNS::SEC and the OpenSSL API, the following individual contributors deserve to be recognised for their significant influence on the development of the RRSIG package.</p>
<p>Andy Vaskys (Network Associates Laboratories) supplied code for RSA.</p>
<p>T.J. Mather provided support for the DSA algorithm.</p>
<p>Dick Franks added support for elliptic curve and Edwards curve algorithms.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2001-2005 RIPE NCC, Olaf M. Kolkman</p>
<p>Copyright (c)2007-2008 NLnet Labs, Olaf M. Kolkman</p>
<p>Portions Copyright (c)2014,2025 Dick Franks</p>
<p>All rights reserved.</p>
<p>Package template (c)2009,2012 O.M.Kolkman and R.W.Franks.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl Net::DNS Net::DNS::RR Net::DNS::SEC <b>RFC4034</b>(3) &lt;https://iana.org/go/rfc4034#section-3&gt;</p>
<p>Algorithm Numbers &lt;https://iana.org/assignments/dns-sec-alg-numbers&gt;</p>
<p>BIND Administrator Reference Manual &lt;https://bind9.readthedocs.io/en/latest/&gt;</p>
