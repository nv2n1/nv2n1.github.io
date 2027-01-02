---
title: "auth_getoption(3)"
name: "auth_getoption"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auth_getoption/"
description: "auth_getoption – Search an option string"
---

<p>auth_getoption – Search an option string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courierauth.h&gt;
char *value=auth_getoption(const char *options, const char *keyword);</code></pre><h2>DESCRIPTION</h2>
<p>This is a convenience function for parsing account options, as received by the callback function invoked by <b></b><b>auth_generic_meta</b>(3)[1], <b></b><b>auth_login_meta</b>(3)[2], <b></b><b>auth_getuserinfo_meta</b>(3)[3], and <b></b><b>auth_passwd</b>(3)[4].</p>
<p><i>options</i> is the <i>options</i> field from authinfo (which can be NULL). As described in <b></b><b>auth_generic_meta</b>(3)[1] (and the others), it is a comma-separated list of “<i>keyword</i>=<i>value</i>” pairs.</p>
<p><b>auth_getoption</b> searches <i>options</i> for a <i>keyword</i>.</p> <h2>RETURNS</h2>
<p>If <i>options</i> does not have the <i>keyword</i>, <b>auth_getoption</b> returns NULL with <i>errno</i> set to ENOENT. Otherwise <b>auth_getoption</b> allocates a buffer for <i>value</i>, and returns it. It is the caller's responsibility to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the returned buffer.</p>
<p><b>auth_getoption</b> returns NULL with <i>errno</i> set to ENOMEM if it cannot allocate a buffer.</p> <h2>SEE ALSO</h2>
<p><b></b><b>authlib</b>(3)[5], <b></b><b>auth_generic_meta</b>(3)[1], <b></b><b>auth_login_meta</b>(3)[2], <b></b><b>auth_getuserinfo_meta</b>(3)[3].</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>auth_generic_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_generic.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>auth_login_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_login.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>auth_getuserinfo_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_getuserinfo.html</p>
<dl> 
<dt> 4.</dt> 
<dd><b>auth_passwd</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_passwd.html</p>
<dl> 
<dt> 5.</dt> 
<dd><b>authlib</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/authlib.html</p>
