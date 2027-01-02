---
title: "auth_sasl_ex(3)"
name: "auth_sasl_ex"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auth_sasl_ex/"
description: "auth_sasl, auth_sasl_ex – SASL implementation"
---

<p>auth_sasl, auth_sasl_ex – SASL implementation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courierauthsasl.h&gt;
int rc=auth_sasl(const char *method, const char *initialresponse, char *(*conversation_func)(const char *, void *)), void *callback_arg, char **authtype_ret, char **authdata_ret);
int rc=auth_sasl_ex(const char *method, const char *initialresponse, const char *externalauth, char *(*conversation_func)(const char *, void *)), void *callback_arg, char **authtype_ret, char **authdata_ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>auth_sasl</b> is a generic SASL server implementation. <i>method</i> is the requested SASL method. At this time <b>auth_sasl</b> knows how to handle the following SASL methods:</p>

<p>•LOGIN</p>

<p>•PLAIN</p>

<p>•CRAM-MD5</p>

<p>•CRAM-SHA1</p>
<p><i>initialresponse</i> is a base64-encoded initial response provided in the client's SASL request. <i>initialresponse</i> must be NULL if an initial response was not included in the client's SASL request.</p>
<p><i>conversation_func</i> is the application-implemented SASL conversation callback function. <i>conversation_func</i> receives a base64-encoded SASL prompt, and the <i>callback_arg</i> argument to <b>auth_sasl</b>. <i>conversation_func</i> must return a buffer containing the base64-encoded reply from the client. <b>auth_sasl</b> will <b><a href="/docs/linux/man/3-free/">free</a></b>(3) this buffer when it's done. <i>conversation_func</i> should return NULL to abort the SASL conversation.</p>
<p><b>auth_sasl_ex</b> is a version of <b>auth_sasl</b> that recognizes the EXTERNAL SASL method. It takes an extra parameter, <i>externalauth</i>. This parameter should be set to indicate an login that was authenticated via some other means, such as, perhaps, an SSL certificate, or NULL if no externally-authenticated identity was established.</p>
<p>If <i>method</i> is not EXTERNAL, <b>auth_sasl_ex</b> is identical to <b>auth_sasl</b>, and <i>externalauth</i> is ignored. Otherwise, if <i>method</i> is EXTERNAL and <i>externalauth</i> is not NULL, <b>auth_sasl_ex</b> returns AUTHSASL_OK, and sets <i>*authtype_ret</i> and <i>*authdata_ret</i> accordingly, so that the subsequent invocation of <b>auth_generic</b>() returns authentication information for the login ID specified by <i>externalauth</i>.</p> <h2>RETURNS</h2>
<p>If the SASL conversation successfully completes, <b>auth_sasl</b> or <b>auth_sasl_ex</b> initializes <i>*authtype_ret</i> and <i>*authdata_ret</i>. They will be set to a <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)-ed buffers that can be directly passed as arguments to <b></b><b>auth_generic_meta</b>(3)[1]. It is the application's responsibility to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) these buffers when it's done with them.</p>
<p><b>auth_sasl</b> or <b>auth_sasl_ex</b> returns AUTHSASL_OK when the SASL conversation successfully completes, and <i>*authtype_ret</i> and <i>*authdata_ret</i> are successfully assembled. Any other return indicates an error condition. Right now two error conditions are defined:</p>
<p>AUTHSASL_ABORTED</p>
<p>The SASL conversation was aborted by the client.</p>
<p>AUTHSASL_ERROR</p>
<p>General error (insufficient memory, or some other reason). Check <i>errno</i> for any clues.</p> <h2>SEE ALSO</h2>
<p><b></b><b>authlib</b>(3)[2], <b></b><b>auth_generic_meta</b>(3)[1].</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>auth_generic_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_generic.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>authlib</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/authlib.html</p>
