---
title: "mceliece8192128pcf_keypair(3)"
name: "mceliece8192128pcf_keypair"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mceliece8192128pcf_keypair/"
description: "mceliece8192128pcf_keypair – Link with -lmceliece."
---

<h3>NAME</h3>
<p>mceliece - C API for the libmceliece implementation of the Classic McEliece cryptosystem</p> <h3>SYNOPSIS</h3>
<p>Using libmceliece:</p>
<dl> 
 
<dd> <pre>#include &lt;mceliece.h&gt;
    </pre> </dd>
</dl>
<p>Link with -lmceliece.</p>
<p>Key generation (for, e.g., mceliece6960119):</p>
<dl> 
 
<dd> <pre>unsigned char pk[mceliece6960119_PUBLICKEYBYTES];
unsigned char sk[mceliece6960119_SECRETKEYBYTES];
mceliece6960119_keypair(pk,sk);
    </pre> </dd>
</dl>
<p>Encapsulation (for, e.g., mceliece6960119):</p>
<dl> 
 
<dd> <pre>unsigned char ct[mceliece6960119_CIPHERTEXTBYTES];
unsigned char k[mceliece6960119_BYTES];
const unsigned char pk[mceliece6960119_PUBLICKEYBYTES];
int ret;
ret = mceliece6960119_enc(ct,k,pk);
    </pre> </dd>
</dl>
<p>Decapsulation (for, e.g., mceliece6960119):</p>
<dl> 
 
<dd> <pre>unsigned char k[mceliece6960119_BYTES];
const unsigned char ct[mceliece6960119_CIPHERTEXTBYTES];
const unsigned char sk[mceliece6960119_SECRETKEYBYTES];
int ret;
ret = mceliece6960119_dec(k,ct,sk);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>libmceliece is an implementation of the <a href="https://classic.mceliece.org">Classic McEliece</a> cryptosystem. The C API for libmceliece provides the following functions:</p>
<dl> 
 
<dd> <pre>mceliece{6960119,6688128,8192128,460896,348864}_keypair
mceliece{6960119,6688128,8192128,460896,348864}_enc
mceliece{6960119,6688128,8192128,460896,348864}_dec
mceliece{6960119,6688128,8192128,460896,348864}f_keypair
mceliece{6960119,6688128,8192128,460896,348864}f_enc
mceliece{6960119,6688128,8192128,460896,348864}f_dec
    </pre> </dd>
</dl>
<p>All of these functions follow the <a href="https://bench.cr.yp.to/call-kem.html">SUPERCOP API for KEMs</a> except that</p>
<ul> <li>the function names are libmceliece-specific instead of crypto_kem_*,</li> <li>message lengths are long long instead of unsigned long long, and</li> <li>the keypair functions return void instead of int.</li>
</ul>
<p>The details below use mceliece6960119 as an example.</p> <h3>KEY GENERATION</h3>
<p>The mceliece6960119_keypair function randomly generates Alice’s secret key sk[0], sk[1], ..., sk[mceliece6960119_SECRETKEYBYTES-1] and Alice’s corresponding public key pk[0], pk[1], ..., pk[mceliece6960119_PUBLICKEYBYTES-1].</p> <h3>ENCAPSULATION</h3>
<p>The mceliece6960119_enc function randomly generates a ciphertext ct[0], ct[1], ..., ct[mceliece6960119_CIPHERTEXTBYTES-1] and the corresponding session key k[0], k[1], ..., k[mceliece6960119_BYTES-1] given Alice’s public key pk[0], pk[1], ..., pk[mceliece6960119_PUBLICKEYBYTES-1]. This function then returns 0.</p>
<p>Exception: If the input public key is not “narrowly decodable” (i.e., if bits at particular positions in pk are set), this function returns -1. Currently the function also handles such public keys by clearing ct and k, but callers should not rely on this.</p>
<p>For {6688128,8192128,460896,348864}{,f}, all byte strings of the correct length are narrowly decodable, and the return value is always 0. For 6960119{,f}, the return value can be -1.</p> <h3>DECAPSULATION</h3>
<p>The mceliece6960119_dec function, given Alice’s secret key sk[0], sk[1], ..., sk[mceliece6960119_SECRETKEYBYTES-1], computes the session key k[0], k[1], ..., k[mceliece6960119_BYTES-1] corresponding to a ciphertext ct[0], ct[1], ..., ct[mceliece6960119_CIPHERTEXTBYTES-1] that was encapsulated to Alice. This function then returns 0.</p>
<p>Exception: If the input ciphertext is not “narrowly decodable” (i.e., if bits at particular positions in ct are set), this function returns -1. Currently this function also handles such ciphertexts by setting all bytes of k to 255, but callers should not rely on this.</p>
<p>For {6688128,8192128,460896,348864}{,f}, all byte strings of the correct length are narrowly decodable, and the return value is always 0. For 6960119{,f}, the return value can be -1.</p> <h3>THE f VARIANTS</h3>
<p>The f variants are internally more complicated than the non-f variants but provide faster key generation. The f variants are interoperable with the non-f variants: for example, a key generated with mceliece6960119f_keypair can decapsulate ciphertexts that were encapsulated with mceliece6960119_enc. The secret-key sizes (and formats) are the same, the enc functions are the same, and the dec functions are the same.</p> <h3>SEE ALSO</h3>
<p><b>mceliece</b>(1), <b>randombytes</b>(3)</p>
