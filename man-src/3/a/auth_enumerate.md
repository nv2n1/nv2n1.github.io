---
title: "auth_enumerate(3)"
name: "auth_enumerate"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auth_enumerate/"
description: "auth_enumerate – Obtain list of accounts"
---

<p>auth_enumerate – Obtain list of accounts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courierauth.h&gt;
auth_enumerate(int (*callback_func) (const char *, uid_t, gid_t, const char *, const char *, const char *, void *), void *callback_arg);</code></pre><h2>DESCRIPTION</h2>
<p><b>auth_enumerate</b> enumerates all of the available accounts. <b>auth_enumerate</b> repeatedly calls <b>callback_func</b>, once for each account. <b>callback_func</b> receives the following arguments:</p>

<p>•Account name.</p>

<p>•Account's numeric userid.</p>

<p>•Account's numeric groupid.</p>

<p>•Account's home directory.</p>

<p>•Account's mailbox (if defined, may be NULL, which indicates the default mailbox location).</p>

<p>•Account's options string (if defined, may be NULL)</p>

<p>•<i>callback_arg</i>, verbatim.</p>
<p>After invoking <b>callback_func</b> for the last account, <b>auth_enumerate</b> invokes <b>callback_func</b> one more time with all parameters set to NULL or 0.</p>
<p>If <b>auth_enumerate</b> encounters an error it will terminate without calling <b>callback_func</b> with all NULL or 0 parameters. This can be used to determine whether a partial list of accounts was received.</p>

<p><br/>
<b>Note</b>
</p><p>Some back-end Courier authentication modules do not implement account enumeration, so this function may not be available in all configurations.</p>
 <h2>SEE ALSO</h2>
<p><b></b><b>authlib</b>(3)[1], <b></b><b>auth_generic_meta</b>(3)[2], <b></b><b>auth_login_meta</b>(3)[3], <b></b><b>auth_getuserinfo_meta</b>(3)[4], <b></b><b>auth_passwd</b>(3)[5].</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>authlib</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/authlib.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>auth_generic_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_generic.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>auth_login_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_login.html</p>
<dl> 
<dt> 4.</dt> 
<dd><b>auth_getuserinfo_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_getuserinfo.html</p>
<dl> 
<dt> 5.</dt> 
<dd><b>auth_passwd</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_passwd.html</p>
