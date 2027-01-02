---
title: "sntrup1013_keypair(3)"
name: "sntrup1013_keypair"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sntrup1013_keypair/"
description: "sntrup1013_keypair – Link with -lntruprime."
---

<h3>NAME</h3>
<p>sntrup - C API for the libntruprime implementation of the Streamlined NTRU Prime cryptosystem</p> <h3>SYNOPSIS</h3>
<p>Using libntruprime:</p>
<dl> 
 
<dd> <pre>#include &lt;ntruprime.h&gt;
    </pre> </dd>
</dl>
<p>Link with -lntruprime.</p>
<p>Key generation (for, e.g., sntrup1277):</p>
<dl> 
 
<dd> <pre>unsigned char pk[sntrup1277_PUBLICKEYBYTES];
unsigned char sk[sntrup1277_SECRETKEYBYTES];
sntrup1277_keypair(pk,sk);
    </pre> </dd>
</dl>
<p>Encapsulation (for, e.g., sntrup1277):</p>
<dl> 
 
<dd> <pre>unsigned char ct[sntrup1277_CIPHERTEXTBYTES];
unsigned char k[sntrup1277_BYTES];
const unsigned char pk[sntrup1277_PUBLICKEYBYTES];
sntrup1277_enc(ct,k,pk);
    </pre> </dd>
</dl>
<p>Decapsulation (for, e.g., sntrup1277):</p>
<dl> 
 
<dd> <pre>unsigned char k[sntrup1277_BYTES];
const unsigned char ct[sntrup1277_CIPHERTEXTBYTES];
const unsigned char sk[sntrup1277_SECRETKEYBYTES];
sntrup1277_dec(k,ct,sk);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>libntruprime is an implementation of the <a href="https://ntruprime.cr.yp.to">Streamlined NTRU Prime</a> cryptosystem. The C API for libntruprime provides the following functions:</p>
<dl> 
 
<dd> <pre>sntrup{653,761,857,953,1013,1277}_keypair
sntrup{653,761,857,953,1013,1277}_enc
sntrup{653,761,857,953,1013,1277}_dec
    </pre> </dd>
</dl>
<p>All of these functions follow the <a href="https://bench.cr.yp.to/call-kem.html">SUPERCOP API for KEMs</a> except that</p>
<ul> <li>the function names are libntruprime-specific instead of crypto_kem_*,</li> <li>message lengths are long long instead of unsigned long long, and</li> <li>the functions return void instead of int.</li>
</ul>
<p>The details below use sntrup1277 as an example.</p> <h3>KEY GENERATION</h3>
<p>The sntrup1277_keypair function randomly generates Alice’s secret key sk[0], sk[1], ..., sk[sntrup1277_SECRETKEYBYTES-1] and Alice’s corresponding public key pk[0], pk[1], ..., pk[sntrup1277_PUBLICKEYBYTES-1].</p> <h3>ENCAPSULATION</h3>
<p>The sntrup1277_enc function randomly generates a ciphertext ct[0], ct[1], ..., ct[sntrup1277_CIPHERTEXTBYTES-1] and the corresponding session key k[0], k[1], ..., k[sntrup1277_BYTES-1] given Alice’s public key pk[0], pk[1], ..., pk[sntrup1277_PUBLICKEYBYTES-1].</p> <h3>DECAPSULATION</h3>
<p>The sntrup1277_dec function, given Alice’s secret key sk[0], sk[1], ..., sk[sntrup1277_SECRETKEYBYTES-1], computes the session key k[0], k[1], ..., k[sntrup1277_BYTES-1] corresponding to a ciphertext ct[0], ct[1], ..., ct[sntrup1277_CIPHERTEXTBYTES-1] that was encapsulated to Alice.</p> <h3>SEE ALSO</h3>
<p><b>sntrup</b>(1), <b>randombytes</b>(3)</p>
