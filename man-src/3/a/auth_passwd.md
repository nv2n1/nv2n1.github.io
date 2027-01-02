---
title: "auth_passwd(3)"
name: "auth_passwd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auth_passwd/"
description: "auth_passwd – Change account's password"
---

<p>auth_passwd – Change account's password</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courierauth.h&gt;
int rc=auth_passwd(const char *service, const char *username, const char *oldpassword, const char *newpassword);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>username</i>'s password is <i>oldpassword</i>, it is replaced with <i>newpassword</i>. <i>service</i> identifies which so-called &quot;service&quot;'s password is changed; like “imap” or “pop3”. Some Courier authentication library's back-end module can use different passwords for different services. <i>service</i> is ignored if this is not the case.</p> <h2>RETURNS</h2>
<p><b>auth_passwd</b> returns 0 if the password was successfully changed. A non-0 error code indicates a failure..</p> <h2>SEE ALSO</h2>
<p><b></b><b>authlib</b>(3)[1], <b></b><b>auth_generic_meta</b>(3)[2], <b></b><b>auth_login_meta</b>(3)[3], <b></b><b>auth_getuserinfo_meta</b>(3)[4], <b></b><b>auth_enumerate</b>(3)[5].</p> <h2>NOTES</h2>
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
<dd><b>auth_enumerate</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_enumerate.html</p>
