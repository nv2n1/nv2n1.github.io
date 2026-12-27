---
title: "BIO_get_md_ctx(3)"
name: "bio_get_md_ctx"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_get_md_ctx/"
description: "BIO_f_md, BIO_set_md, BIO_get_md, BIO_get_md_ctx – message digest BIO filter"
---

<p>BIO_f_md, BIO_set_md, BIO_get_md, BIO_get_md_ctx – message digest BIO filter</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 #include &lt;openssl/evp.h&gt;
 const BIO_METHOD *BIO_f_md(void);
 int BIO_set_md(BIO *b, EVP_MD *md);
 int BIO_get_md(BIO *b, EVP_MD **mdp);
 int BIO_get_md_ctx(BIO *b, EVP_MD_CTX **mdcp);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_f_md()</b> returns the message digest BIO method. This is a filter BIO that digests any data passed through it. It is a BIO wrapper for the digest routines <b>EVP_DigestInit()</b>, <b>EVP_DigestUpdate()</b> and <b>EVP_DigestFinal()</b>.</p>
<p>Any data written or read through a digest BIO using <b>BIO_read_ex()</b> and <b>BIO_write_ex()</b> is digested.</p>
<p><b>BIO_gets()</b>, if its <b>size</b> parameter is large enough finishes the digest calculation and returns the digest value. <b>BIO_puts()</b> is not supported.</p>
<p><b>BIO_reset()</b> reinitialises a digest BIO.</p>
<p><b>BIO_set_md()</b> sets the message digest of BIO <b>b</b> to <b>md</b>: this must be called to initialize a digest BIO before any data is passed through it. It is a <b>BIO_ctrl()</b> macro.</p>
<p><b>BIO_get_md()</b> places a pointer to the digest BIOs digest method in <b>mdp</b>. It is a <b>BIO_ctrl()</b> macro.</p>
<p><b>BIO_get_md_ctx()</b> returns the digest BIOs context into <b>mdcp</b>.</p> <h2>NOTES</h2>
<p>The context returned by <b>BIO_get_md_ctx()</b> can be used in calls to <b>EVP_DigestFinal()</b> and also the signature routines <b>EVP_SignFinal()</b> and <b>EVP_VerifyFinal()</b>.</p>
<p>The context returned by <b>BIO_get_md_ctx()</b> is an internal context structure. Changes made to this context will affect the digest BIO itself and the context pointer will become invalid when the digest BIO is freed.</p>
<p>After the digest has been retrieved from a digest BIO it must be reinitialized by calling <b>BIO_reset()</b>, or <b>BIO_set_md()</b> before any more data is passed through it.</p>
<p>If an application needs to call <b>BIO_gets()</b> or <b>BIO_puts()</b> through a chain containing digest BIOs then this can be done by prepending a buffering BIO.</p>
<p>Calling <b>BIO_get_md_ctx()</b> will return the context and initialize the BIO state. This allows applications to initialize the context externally if the standard calls such as <b>BIO_set_md()</b> are not sufficiently flexible.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_f_md()</b> returns the digest BIO method.</p>
<p><b>BIO_set_md()</b>, <b>BIO_get_md()</b> and <b>BIO_md_ctx()</b> return 1 for success and &lt;=0 for failure.</p> <h2>EXAMPLES</h2>
<p>The following example creates a BIO chain containing an SHA1 and MD5 digest BIO and passes the string &quot;Hello World&quot; through it. Error checking has been omitted for clarity.</p>

<pre> BIO *bio, *mdtmp;
 char message[] = &quot;Hello World&quot;;
 bio = BIO_new(BIO_s_null());
 mdtmp = BIO_new(BIO_f_md());
 BIO_set_md(mdtmp, EVP_sha1());
 /*
  * For BIO_push() we want to append the sink BIO and keep a note of
  * the start of the chain.
  */
 bio = BIO_push(mdtmp, bio);
 mdtmp = BIO_new(BIO_f_md());
 BIO_set_md(mdtmp, EVP_md5());
 bio = BIO_push(mdtmp, bio);
 /* Note: mdtmp can now be discarded */
 BIO_write(bio, message, strlen(message));
</pre>
<p>The next example digests data by reading through a chain instead:</p>

<pre> BIO *bio, *mdtmp;
 char buf[1024];
 int rdlen;
 bio = BIO_new_file(file, &quot;rb&quot;);
 mdtmp = BIO_new(BIO_f_md());
 BIO_set_md(mdtmp, EVP_sha1());
 bio = BIO_push(mdtmp, bio);
 mdtmp = BIO_new(BIO_f_md());
 BIO_set_md(mdtmp, EVP_md5());
 bio = BIO_push(mdtmp, bio);
 do {
     rdlen = BIO_read(bio, buf, sizeof(buf));
     /* Might want to do something with the data here */
 } while (rdlen &gt; 0);
</pre>
<p>This next example retrieves the message digests from a BIO chain and outputs them. This could be used with the examples above.</p>

<pre> BIO *mdtmp;
 unsigned char mdbuf[EVP_MAX_MD_SIZE];
 int mdlen;
 int i;
 mdtmp = bio;   /* Assume bio has previously been set up */
 do {
     EVP_MD *md;
     mdtmp = BIO_find_type(mdtmp, BIO_TYPE_MD);
     if (!mdtmp)
         break;
     BIO_get_md(mdtmp, &amp;md);
     printf(&quot;%s digest&quot;, OBJ_nid2sn(EVP_MD_get_type(md)));
     mdlen = BIO_gets(mdtmp, mdbuf, EVP_MAX_MD_SIZE);
     for (i = 0; i &lt; mdlen; i++) printf(&quot;:%02X&quot;, mdbuf[i]);
     printf(&quot;\n&quot;);
     mdtmp = BIO_next(mdtmp);
 } while (mdtmp);
 BIO_free_all(bio);
</pre> <h2>BUGS</h2>
<p>The lack of support for <b>BIO_puts()</b> and the non standard behaviour of <b>BIO_gets()</b> could be regarded as anomalous. It could be argued that <b>BIO_gets()</b> and <b>BIO_puts()</b> should be passed to the next BIO in the chain and digest the data passed through and that digests should be retrieved using a separate <b>BIO_ctrl()</b> call.</p> <h2>HISTORY</h2>
<p>Before OpenSSL 1.0.0., the call to <b>BIO_get_md_ctx()</b> would only work if the BIO was initialized first.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
