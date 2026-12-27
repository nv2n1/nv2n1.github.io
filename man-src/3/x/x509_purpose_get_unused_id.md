---
title: "X509_PURPOSE_get_unused_id(3)"
name: "x509_purpose_get_unused_id"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_purpose_get_unused_id/"
description: "X509_check_purpose, X509_PURPOSE_get_count, X509_PURPOSE_get_unused_id, X509_PURPOSE_get_by_sname, X509_PURPOSE_get_by_id, X509_PURPOSE_add, X509_PURPOSE_cleanup, X509_PURPOSE_get0, X509_PURPOSE_get_id, X509_PURPOSE_get0_name, X509_PURPOSE_get0_sname, X509_PURPOSE_get_trust, X509_PURPOSE_set – functions related to checking the purpose of a certificate"
---

<p>X509_check_purpose, X509_PURPOSE_get_count, X509_PURPOSE_get_unused_id, X509_PURPOSE_get_by_sname, X509_PURPOSE_get_by_id, X509_PURPOSE_add, X509_PURPOSE_cleanup, X509_PURPOSE_get0, X509_PURPOSE_get_id, X509_PURPOSE_get0_name, X509_PURPOSE_get0_sname, X509_PURPOSE_get_trust, X509_PURPOSE_set - functions related to checking the purpose of a certificate</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509v3.h&gt;
 int X509_check_purpose(const X509 *x, int id, int ca);
 int X509_PURPOSE_get_count(void);
 int X509_PURPOSE_get_unused_id(OSSL_LIB_CTX *libctx);
 int X509_PURPOSE_get_by_sname(const char *sname);
 int X509_PURPOSE_get_by_id(int id);
 int X509_PURPOSE_add(int id, int trust, int flags,
                      int (*ck) (const X509_PURPOSE *, const X509 *, int),
                      const char *name, const char *sname, void *arg);
 void X509_PURPOSE_cleanup(void);
 X509_PURPOSE *X509_PURPOSE_get0(int idx);
 int X509_PURPOSE_get_id(const X509_PURPOSE *);
 char *X509_PURPOSE_get0_name(const X509_PURPOSE *xp);
 char *X509_PURPOSE_get0_sname(const X509_PURPOSE *xp);
 int X509_PURPOSE_get_trust(const X509_PURPOSE *xp);
 int X509_PURPOSE_set(int *p, int purpose);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_check_purpose()</b> checks if certificate <i>x</i> was created with the purpose represented by <i>id</i>. If <i>ca</i> is nonzero, then certificate <i>x</i> is checked to determine if it's a possible CA with various levels of certainty possibly returned. The certificate <i>x</i> must be a complete certificate otherwise the function returns an error.</p>
<p>Below are the potential ID's that can be checked:</p>

<pre> # define X509_PURPOSE_SSL_CLIENT        1
 # define X509_PURPOSE_SSL_SERVER        2
 # define X509_PURPOSE_NS_SSL_SERVER     3
 # define X509_PURPOSE_SMIME_SIGN        4
 # define X509_PURPOSE_SMIME_ENCRYPT     5
 # define X509_PURPOSE_CRL_SIGN          6
 # define X509_PURPOSE_ANY               7
 # define X509_PURPOSE_OCSP_HELPER       8
 # define X509_PURPOSE_TIMESTAMP_SIGN    9
 # define X509_PURPOSE_CODE_SIGN        10
</pre>
<p>The checks performed take into account the X.509 extensions keyUsage, extendedKeyUsage, and basicConstraints.</p>
<p>No actual check is performed if <i>id</i> is -1.</p>
<p><b>X509_PURPOSE_get_count()</b> returns the number of currently defined purposes.</p>
<p><b>X509_PURPOSE_get_unused_id()</b> returns the smallest purpose id not yet used, which is guaranteed to be unique and larger than <b>X509_PURPOSE_MAX</b>. The <i>libctx</i> parameter should be used to provide the library context. It is currently ignored as the purpose mapping table is global.</p>
<p><b>X509_PURPOSE_get_by_sname()</b> returns the index of the purpose with the given short name or -1 if not found.</p>
<p><b>X509_PURPOSE_get_by_id()</b> returns the index of the purpose with the given id or -1 if not found.</p>
<p><b>X509_PURPOSE_add()</b> adds or modifies a purpose entry identified by <i>sname</i>. Unless the id stays the same for an existing entry, <i>id</i> must be fresh, which can be achieved by using the result of <b>X509_PURPOSE_get_unused_id()</b>. The function also sets in the entry the trust id <i>trust</i>, the given <i>flags</i>, the purpose (long) name <i>name</i>, the short name <i>sname</i>, the purpose checking function <i>ck</i> of type <b>int (*) (const X509_PURPOSE *, const X509 *, int)</b>, and its user data <i>arg</i> which may be retrieved via the <b>X509_PURPOSE</b> pointer.</p>
<p><b>X509_PURPOSE_cleanup()</b> removes all purposes that are not pre-defined.</p>
<p><b>X509_PURPOSE_get0()</b> returns an <b>X509_PURPOSE</b> pointer or NULL on error.</p>
<p><b>X509_PURPOSE_get_id()</b> returns the id of the given <b>X509_PURPOSE</b> structure.</p>
<p><b>X509_PURPOSE_get0_name()</b> returns the (long) name of the given <b>X509_PURPOSE</b>.</p>
<p><b>X509_PURPOSE_get0_sname()</b> returns the short name of the given <b>X509_PURPOSE</b>.</p>
<p><b>X509_PURPOSE_get_trust()</b> returns the trust id of the given <b>X509_PURPOSE</b>.</p>
<p><b>X509_PURPOSE_set()</b> assigns the given <i>purpose</i> id to the location pointed at by <i>p</i>. This resets to the any purpose if <i>purpose</i> is <b>X509_PURPOSE_DEFAULT_ANY</b>.</p> <h2>NOTES</h2>
<p><b>X509_check_purpose()</b> fills in various internal fields of the certificate structure <i>x</i>. This is safe despite the <i>x</i> argument's type change to <i>const X509 *</i> as of OpenSSL 4.0.</p> <h2>RETURN VALUES</h2>
<p><b>X509_check_purpose()</b> returns the following values. For non-CA checks</p>
<dl> 
<dt>-1 an error condition has occurred</dt> 
 
<dt> 1 if the certificate was created to perform the purpose represented by <i>id</i></dt> 
 
<dt> 0 if the certificate was not created to perform the purpose represented by <i>id</i></dt> 

</dl>
<p>For CA checks the below integers could be returned with the following meanings:</p>
<dl> 
<dt>-1 an error condition has occurred</dt> 
 
<dt> 0 not a CA or does not have the purpose represented by <i>id</i></dt> 
 
<dt> 1 is a CA.</dt> 
 
<dt> 2 Only possible in old versions of openSSL when basicConstraints are absent. New versions will not return this value. May be a CA</dt> 
 
<dt> 3 basicConstraints absent but self signed V1.</dt> 
 
<dt> 4 basicConstraints absent but keyUsage present and keyCertSign asserted.</dt> 
 
<dt> 5 legacy Netscape specific CA Flags present</dt> 

</dl>
<p><b>X509_PURPOSE_get_count()</b> returns the number of currently defined purposes.</p>
<p><b>X509_PURPOSE_get_unused_id()</b> returns the smallest purpose id not yet used.</p>
<p><b>X509_PURPOSE_get_by_sname()</b> returns the index of the purpose with the given short name or -1 if not found.</p>
<p><b>X509_PURPOSE_get_by_id()</b> returns the index of the purpose with the given id or -1 if not found.</p>
<p>int <b>X509_PURPOSE_add()</b> returns 1 on success, 0 on error.</p>
<p><b>X509_PURPOSE_cleanup()</b> does not return anything.</p>
<p><b>X509_PURPOSE_get0()</b> returns an <b>X509_PURPOSE</b> pointer or NULL on error.</p>
<p><b>X509_PURPOSE_get_id()</b> returns the id of the given <b>X509_PURPOSE</b> structure.</p>
<p><b>X509_PURPOSE_get0_name()</b> returns the (long) name of the given <b>X509_PURPOSE</b>.</p>
<p><b>X509_PURPOSE_get0_sname()</b> returns the short name of the given <b>X509_PURPOSE</b>.</p>
<p><b>X509_PURPOSE_get_trust()</b> returns the trust id of the given <b>X509_PURPOSE</b>.</p>
<p><b>X509_PURPOSE_set()</b> returns 1 on success, 0 on error.</p> <h2>BUGS</h2>
<p>The X509_PURPOSE implementation so far is not thread-safe. There may be race conditions retrieving purpose information while <b>X509_PURPOSE_add()</b> or X509_PURPOSE_cleanup(void) is being called.</p> <h2>HISTORY</h2>
<p><b>X509_PURPOSE_get_unused_id()</b> was added in OpensSL 3.5.</p>
<p><b>X509_check_purpose()</b> had its <b>X509</b> parameter converted to const in OpenSSL 4.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2026 The OpenSSL Project Authors. All Rights Reserved. Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
