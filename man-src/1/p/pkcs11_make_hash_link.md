---
title: "pkcs11_make_hash_link(1)"
name: "pkcs11_make_hash_link"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcs11_make_hash_link/"
description: "pkcs11_make_hash_link – SmartCard PKCS#11 create a CA certificate link"
---

<p>pkcs11_make_hash_link – SmartCard PKCS#11 create a CA certificate link</p> <h2>SYNTAX</h2>
<p>pkcs11_make_hash_link</p> <h2>DESCRIPTION</h2>
<p>pkcs11_make_hash_link creates a symbolic hash-link for each CA certificate and each CRL in the given directory.</p> <h2>EXAMPLE</h2>
<pre>$ cd /etc/pam_pkcs11/cacerts
$ ls -l
total 4
-rw-r--r-- 1 root root 985 avr  4  2007 testCA-cacert.der
$ sudo pkcs11_make_hash_link
$ ls -l
total 4
lrwxrwxrwx 1 root root  17 déc 17 11:27 d0e0e6f3.0 -&gt; testCA-cacert.der
-rw-r--r-- 1 root root 985 avr  4  2007 testCA-cacert.der</pre> <h2>AUTHORS</h2>
<p>Juan Antonio Martinez &lt;jonsito@teleline.es&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-pam_pkcs11/">pam_pkcs11</a>(8) <br/> PAM-PKCS11 User Manual</p>
