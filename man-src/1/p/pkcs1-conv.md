---
title: "pkcs1-conv(1)"
name: "pkcs1-conv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcs1-conv/"
description: "pkcs1-conv – convert keys from PKCS#1 format to s-expression format"
---

<p>pkcs1-conv – convert keys from PKCS#1 format to s-expression format</p> <h2>SYNOPSIS</h2>
<pre><code>pkcs1-conv [{--private-rsa-key|--public-rsa-key|--public-key-info} [--base-64]] &lt; FILE</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pkcs1-conv</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>pkcs1-conv</b> converts private and public RSA keys from PKCS #1 format to sexp format.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
<p>By default pkcs1-conv expects a PEM-encapsulated RSA key on standard input, and will determine its type from the Pre-Encapsulation Boundary. To convert a DER-encoded (non PEM-encoded) key, one of the first three options below must be used:</p>
<dl> 
<dt><b>--private-rsa-key</b></dt> 
<dd>Specify that a DER-encoded RSAPrivateKey, as defined by PKCS #1 (RFC 3447), and described in section A.1.2 of its appendix A, is to be expected as input.</dd> 
<dt><b>--public-rsa-key</b></dt> 
<dd>Specify that a DER-encoded RSAPublicKey, as defined by PKCS #1 (RFC 3447), and described in section A.1.1 of its appendix A, is to be expected as input.</dd> 
<dt><b>--public-key-info</b></dt> 
<dd>Specify that a DER-encoded SubjectPublicKeyInfo, as defined by PKCS #6, and described in section A.1 of its appendix A, encapsulating an RSAPublicKey, is to be expected as input.</dd> 
<dt><b>--base-64</b></dt> 
<dd>Together with --private-rsa-key, --public-rsa-key, or --public-key-info, specify that base64 encoding is applied on top of the DER encoding.</dd> 
<dt><b>-?, --help</b></dt> 
<dd>Show summary of options (not implemented).</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>pkcs1-conv will complain and exit with a status of 1 if the input doesn't match expectations. In PEM mode (when no option is used), if no PEM block is found, pkcs1-conv will output nothing but exit with a zero status.</p> <h2>EXAMPLES</h2>
<pre>$ openssl genrsa -out privkey.pem
$ pkcs1-conv &lt; privkey.pem &gt; privkey.sexp
$ openssl rsa -in privkey.pem -outform DER -out privkey.der
$ openssl rsa -in privkey.pem -outform DER -pubout -out pubkey.der
$ pkcs1-conv --rsa-private-key &lt; privkey.der &gt; privkey.sexp
$ pkcs1-conv --public-key-info &lt; pubkey.der &gt; pubkey.sexp</pre> <h2>SEE ALSO</h2>
<p><b>ssh-conv</b>(1), <b>sexp-conv</b>(1), <b>rsa</b>(1SSL), <b>genrsa</b>(1SSL), RFC 3447.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Magnus Holmgren &lt;holmgren@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Magnus Holmgren.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
