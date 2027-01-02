---
title: "auth_meta(3)"
name: "auth_meta"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auth_meta/"
description: "auth_meta – Authentication metadata"
---

<p>auth_meta – Authentication metadata</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courierauth.h&gt;
struct auth_meta *meta=auth_meta_init_default(void);
void auth_meta_destroy_default(struct auth_meta *meta);</code></pre><h2>DESCRIPTION</h2>
<p>The auth_meta structure provides additional, optional metadata for <b>auth_login_meta</b>(3), <b>auth_generic_meta</b>(3), and <b>auth_getuserinfo_meta</b>(3).</p>
 <pre>struct auth_meta {
    char **envvars;
};</pre> <p>Description of the above fields:</p>
<p>envvars</p>
<p>An array of opaque “<i>name</i>=<i>value</i>” strings, ending with a null pointer.</p>
<p>The library recognizes the following <i>envvars</i> variables:</p>
<p>TCPREMOTEIP</p>
<p>The IP address the authentication request came from.</p> <h3>Initializing a default auth_meta</h3>
<p><b>auth_meta_init_default</b> creates an auth_meta with default values. A NULL pointer gets returned if the object could not be created. <b>auth_meta_destroy_default</b> frees the object and all memory used by it, after it is no longer needed.</p>
<p>Typical usage:</p>

<p>•<b>auth_meta_init_default</b> gets called to create an auth_meta.</p>

<p>•The pointer to the new auth_meta gets passed to <b>auth_login_meta</b>(3), <b>auth_generic_meta</b>(3) or <b>auth_getuserinfo_meta</b>(3).</p>

<p>•<b>auth_meta_destroy_default</b> deallocates and frees auth_meta's memory.</p> <h3>Default auth_meta values</h3>
<p><b>auth_meta_init_default</b> creates an auth_meta with the following values:</p>

<p>•The <b>TCPREMOTEIP</b> environment variable, if set, is placed in the TCPREMOTEIP <i>envvars</i></p> <h2>SEE ALSO</h2>
<p><b></b><b>authlib</b>(3)[1], <b></b><b>auth_login_meta</b>(3)[2], <b></b><b>auth_generic_meta</b>(3)[3], <b></b><b>auth_getuserinfo_meta</b>(3)[4]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>authlib</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/authlib.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>auth_login_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_login.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>auth_generic_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_generic.html</p>
<dl> 
<dt> 4.</dt> 
<dd><b>auth_getuserinfo_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_getuserinfo.html</p>
