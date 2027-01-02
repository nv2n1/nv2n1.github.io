---
title: "Crypt::OpenSSL::DSA(3)"
name: "crypt-openssl-dsa"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-openssl-dsa/"
description: "Crypt::OpenSSL::DSA – Digital Signature Algorithm using OpenSSL"
---

<p>Crypt::OpenSSL::DSA – Digital Signature Algorithm using OpenSSL</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::OpenSSL::DSA;
  # generate keys and write out to PEM files
  my $dsa = Crypt::OpenSSL::DSA-&gt;generate_parameters( 512 );
  $dsa-&gt;generate_key;
  $dsa-&gt;write_pub_key( $filename );
  $dsa-&gt;write_priv_key( $filename );
  # using keys from PEM files
  my $dsa_priv = Crypt::OpenSSL::DSA-&gt;read_priv_key( $filename );
  my $sig      = $dsa_priv-&gt;sign($message);
  my $dsa_pub  = Crypt::OpenSSL::DSA-&gt;read_pub_key( $filename );
  my $valid    = $dsa_pub-&gt;verify($message, $sig);
  # using keys from PEM strings
  my $dsa_priv = Crypt::OpenSSL::DSA-&gt;read_priv_key_str( $key_string );
  my $sig      = $dsa_priv-&gt;sign($message);
  my $dsa_pub  = Crypt::OpenSSL::DSA-&gt;read_pub_key_str( $key_string );
  my $valid    = $dsa_pub-&gt;verify($message, $sig);</code></pre><h2>DESCRIPTION</h2>
<p>Crypt::OpenSSL::DSA implements the DSA (Digital Signature Algorithm) signature verification system.</p>
<p>It is a thin XS wrapper to the DSA functions contained in the OpenSSL crypto library, located at http://www.openssl.org</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>$dsa = Crypt::OpenSSL::DSA-&gt;generate_parameters( $bits, $seed );</dt> 
<dd>Returns a new DSA object and generates the p, q and g parameters necessary to generate keys. <p>bits is the length of the prime to be generated; the DSS allows a maximum of 1024 bits.</p> </dd> 
<dt>$dsa = Crypt::OpenSSL::DSA-&gt;read_params( $filename );</dt> 
<dd>Reads in a parameter PEM file and returns a new DSA object with the p, q and g parameters necessary to generate keys.</dd> 
<dt>$dsa = Crypt::OpenSSL::DSA-&gt;read_pub_key( $filename );</dt> 
<dd>Reads in a public key PEM file and returns a new DSA object that can be used to verify DSA signatures.</dd> 
<dt>$dsa = Crypt::OpenSSL::DSA-&gt;read_priv_key( $filename );</dt> 
<dd>Reads in a private key PEM file and returns a new DSA object that can be used to sign messages.</dd> 
<dt>$dsa = Crypt::OpenSSL::DSA-&gt;read_pub_key_str( $key_string );</dt> 
<dd>Reads in a public key PEM string and returns a new DSA object that can be used to verify DSA signatures. The string should include the -----BEGIN...----- and -----END...----- lines.</dd> 
<dt>$dsa = Crypt::OpenSSL::DSA-&gt;read_priv_key_str( $key_string );</dt> 
<dd>Reads in a private key PEM string and returns a new DSA object that can be used to sign messages. The string should include the -----BEGIN...----- and -----END...----- lines.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt>$dsa-&gt;generate_key;</dt> 
<dd>Generates private and public keys, assuming that $dsa is the return value of generate_parameters.</dd> 
<dt>$sig_size = $dsa-&gt;get_sig_size( );</dt> 
<dd>Returns the maximum size of an ASN.1 encoded DSA signature for key dsa in bytes.  <pre> 512-bit keys = 48
1024-bit keys = 48
2024-bit keys = 72
3072-bit keys = 72
    </pre> <p>ASN.1 dsa signatures consist of:</p> <p>Sequence 1-byte (0x30) Length 1-byte Integer 1-byte (0x02) Length 1-byte (0x14) = 20 r 20-bytes or 21-bytes Integer 1-byte (0x02) Length 1-byte (0x14) = 20 s 20-bytes or 21-bytes</p> <p>30 2C 02 14 6C.70.50.7C.93.A8.B5.EC.1E.A1.5E.C5.73.AA.0F.EA.4D.BE.42.7A 02 14 4E.AD.E6.BB.72.54.92.30.2B.03.AB.53.5D.3D.6E.88.B8.AA.D6.30</p> <p>Note that the above signature is 46 bytes long - the extra two bytes are used only when r and/or s are larger than or equal to 2^159. The extra bytes are used to distinguish positive from negative values.</p> <p>All that to say if you are using <b>get_sig_size()</b> to determine the size of r + s depending on the size of the key you can subtract 8 bytes for the ASN.1 overhead.</p> </dd> 
<dt>$sig = $dsa-&gt;sign( $message );</dt> 
<dd>Signs $message, returning the signature. Note that $meesage cannot exceed 20 characters in length. <p>$dsa is the signer's private key.</p> </dd> 
<dt>$sig_obj = $dsa-&gt;do_sign( $message );</dt> 
<dd>Similar to &quot;sign&quot;, but returns a Crypt::OpenSSL::DSA::Signature object.</dd> 
<dt>$valid = $dsa-&gt;verify( $message, $sig );</dt> 
<dd>Verifies that the $sig signature for $message is valid. <p>$dsa is the signer's public key.</p> <p>Note: it croaks if the underlying library call returns error (-1).</p> </dd> 
<dt>$valid = $dsa-&gt;do_verify( $message, $sig_obj );</dt> 
<dd>Similar to &quot;verify&quot;, but uses a Crypt::OpenSSL::DSA::Signature object. <p>Note: it croaks if the underlying library call returns error (-1).</p> </dd> 
<dt>$dsa-&gt;write_params( $filename );</dt> 
<dd>Writes the parameters into a PEM file.</dd> 
<dt>$dsa-&gt;write_pub_key( $filename );</dt> 
<dd>Writes the public key into a PEM file.</dd> 
<dt>$dsa-&gt;write_priv_key( $filename );</dt> 
<dd>Writes the private key into a PEM file.</dd> 
<dt>$p = $dsa-&gt;get_p, $dsa-&gt;set_p($p)</dt> 
<dd>Gets/sets the prime number in binary format.</dd> 
<dt>$q = $dsa-&gt;get_q, $dsa-&gt;set_q($q)</dt> 
<dd>Gets/sets the subprime number (q | p-1) in binary format.</dd> 
<dt>$g = $dsa-&gt;get_g, $dsa-&gt;set_g($g)</dt> 
<dd>Gets/sets the generator of subgroup in binary format.</dd> 
<dt>$pub_key = $dsa-&gt;get_pub_key, $dsa-&gt;set_pub_key($pub_key)</dt> 
<dd>Gets/sets the public key (y = g^x) in binary format.</dd> 
<dt>$priv_key = $dsa-&gt;get_priv_key, $dsa-&gt;set_priv_key($priv_key)</dt> 
<dd>Gets/sets the private key in binary format.</dd>
</dl> <h2>NOTES</h2>
<p>Crpyt::DSA is a more mature Perl DSA module, but can be difficult to install, because of the Math::Pari requirement.</p>
<p>Comments, suggestions, and patches welcome.</p> <h2>AUTHOR</h2>
<p>T.J. Mather, &lt;tjmather@maxmind.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 T.J. Mather. Crypt::OpenSSL::DSA is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Paid support is available directly from the author of this package. Please see &lt;http://www.maxmind.com/app/opensourceservices&gt; for more details.</p> <h2>SEE ALSO</h2>
<p>Crypt::OpenSSL::DSA::Signature</p>
<p>Crypt::DSA, Crypt::OpenSSL::RSA</p>
<p>Net::DNS::SEC</p>
