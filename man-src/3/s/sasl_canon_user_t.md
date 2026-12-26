---
title: "sasl_canon_user_t(3)"
name: "sasl_canon_user_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_canon_user_t/"
description: "sasl_canon_user_t – Cyrus SASL documentation"
---

<p>sasl_canon_user_t – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_canon_user_t(sasl_conn_t *conn, void *context, const char *user, unsigned ulen,
                      unsigned flags, const char *user_realm, char *out_user,
                      unsigned out_umax, unsigned *out_ulen)</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_canon_user_t(sasl_conn_t *conn,</b></dt> 
 
<dt><b>void *context,</b></dt> 
 
<dt><b>const char *user,</b></dt> 
 
<dt><b>unsigned ulen,</b></dt> 
 
<dt><b>unsigned flags,</b></dt> 
 
<dt><b>const char *user_realm,</b></dt> 
 
<dt><b>char *out_user,</b></dt> 
 
<dt><b>unsigned out_umax,</b></dt> 
 
<dt><b>unsigned *out_ulen)</b></dt> 
<dd><b>sasl_canon_user_t</b> is the callback for an application-supplied user canonicalization function. This function is subject to the requirements that all user canonicalization functions are: It must copy the result into the output buffers, but the output buffers and the input buffers may be the same.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>context</b> – context from the callback record</li> <li><b>user</b> – un-canonicalized username</li> <li><b>ulen</b> – length of user</li> <li><b>flags</b> – Either SASL_CU_AUTHID (indicating the authentication ID is being canonicalized) or SASL_CU_AUTHZID (indicating the authorization ID is to be canonicalized) or a bitwise OR of the the two.</li> <li><b>user_realm</b> – Realm of authentication.</li> <li><b>out_user</b> – The output buffer for the canonicalized username</li> <li><b>out_umax</b> – Maximum length for out_user</li> <li><b>out_ulen</b> – Actual length of out_user</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success. See <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt; for a full list of SASL error codes.</dd>
</dl>
<h2>CONFORMING TO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-sasl/">sasl</a>(3) &lt;#std-saslman-sasl-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;, <a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;#std-saslman-sasl_callbacks-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
