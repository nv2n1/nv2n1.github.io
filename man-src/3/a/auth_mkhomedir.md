---
title: "auth_mkhomedir(3)"
name: "auth_mkhomedir"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auth_mkhomedir/"
description: "auth_mkhomedir – Autocreate a new account's home directory"
---

<p>auth_mkhomedir – Autocreate a new account's home directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courierauth.h&gt;
int rc=auth_mkhomedir(struct authinfo *auth);</code></pre><h2>DESCRIPTION</h2>
<p>A <i>callback_func</i> that's passed as a parameter to <b></b><b>auth_getuserinfo_meta</b>(3)[1] can invoke this function to automatically create a new account's home directory, if the authlib client is running as root, forwarding the authinfo pointer from the callback.</p>
<p><b>auth_mkhomedir</b>() checks if the <b>AUTH_MKHOMEDIR_SKEL</b> environment variable is set, and if the authenticated account's home directory does not exist. If the environment variable is set it must point to a directory like /etc/skel that contains a template for the contents of a new account's home directory.</p>
<p>If <b>AUTH_MKHOMEDIR_SKEL</b> is not set, or if the home directory exists, <b>auth_mkhomedir</b>() does nothing and returns 0. Otherwise the account's home directory gets created, and the contents of the <b>AUTH_MKHOMEDIR_SKEL</b> directory get recursively copied into the new home directory. The permissions of <b>AUTH_MKHOMEDIR_SKEL</b> and its contents are preserved, and the owner userid and groupid is set to the authenticated account's userid and groupid.</p> <h2>RETURNS</h2>
<p><b>auth_mkhomedir</b>() returns a non-zero value if an error occurred while creating the new account's home directory. <b>auth_mkhomedir</b>() returns zero if the new account's home directory was created successfully, or if the account's home directory already exists.</p> <h2>SEE ALSO</h2>
<p><b></b><b>authlib</b>(3)[2], <b></b><b>auth_getuserinfo_meta</b>(3)[1].</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>auth_getuserinfo_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_getuserinfo.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>authlib</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/authlib.html</p>
