---
title: "Crypt::OpenSSL::DSA::Signature(3)"
name: "crypt-openssl-dsa-signature"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-openssl-dsa-signature/"
description: "Crypt::OpenSSL::DSA::Signature"
---

<pre>  Crypt::OpenSSL::DSA::Signature - Digital Signature Object
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::OpenSSL::DSA;
  my $dsa_priv = Crypt::OpenSSL::DSA-&gt;read_priv_key( $filename );
  my $sig_obj = $dsa_priv-&gt;do_sign($message);
  my $dsa_pub = Crypt::OpenSSL::DSA-&gt;read_pub_key( $filename );
  my $valid = $dsa_pub-&gt;do_verify($message, $sig_obj);
  my $sig_size = $dsa_priv-&gt;get_sig_size();
  my $r = $sig_obj-&gt;get_r;
  my $s = $sig_obj-&gt;get_s;
  my $sig_obj2 = Crypt::OpenSSL::DSA::Signature-&gt;new();
  $sig_obj2-&gt;set_r($r);
  $sig_obj2-&gt;set_s($s);
  my $valid = $dsa_pub-&gt;do_verify($message, $sig_obj2);</code></pre><h2>CLASS METHODS</h2>
<dl> 
<dt>$sig_obj = Crypt::OpenSSL::DSA::Signature-&gt;<b>new()</b>;</dt> 
<dd>Create a new DSA Signature Object. You will need to call set_r and set_s after you create this.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt>$r = $sig_obj-&gt;get_r;</dt> 
<dd>Gets first member of signature pair.</dd> 
<dt>$s = $sig_obj-&gt;get_s;</dt> 
<dd>Gets second member of signature pair.</dd> 
<dt>$r = $sig_obj-&gt;set_r;</dt> 
<dd>Sets first member of signature pair.</dd> 
<dt>$s = $sig_obj-&gt;set_s;</dt> 
<dd>Sets second member of signature pair.</dd>
</dl> <h2>AUTHOR</h2>
<p>T.J. Mather, &lt;tjmather@maxmind.com&gt;</p> <h2>SEE ALSO</h2>
<p>Crypt::OpenSSL::DSA</p>
