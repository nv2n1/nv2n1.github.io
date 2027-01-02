---
title: "aa_find_mountpoint(2)"
name: "aa_find_mountpoint"
section: "2"
letter: "a"
url: "/docs/linux/man/2-aa_find_mountpoint/"
description: "aa_is_enabled – determine if apparmor is available"
---

<p>aa_is_enabled – determine if apparmor is available</p>
<p>aa_find_mountpoint - find where the apparmor interface filesystem is mounted</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/apparmor.h&gt;
int aa_is_enabled(void);
int aa_find_mountpoint(char **mnt);</code></pre><p>Link with -lapparmor when compiling.</p><h2>DESCRIPTION</h2>
<p>The aa_is_enabled function returns true (1) if apparmor is enabled. If it isn't it sets the <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) to reflect the reason it is not enabled and returns 0.</p>
<p>The aa_find_mountpoint function finds where the apparmor filesystem is mounted on the system, and returns a string containing the mount path. It is the caller's responsibility to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the returned path.</p> <h2>RETURN VALUE</h2>
<p><b>aa_is_enabled</b> On success 1 is returned. On error, 0 is returned, and <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) is set appropriately.</p>
<p><b>aa_find_mountpoint</b> On success zero is returned. On error, -1 is returned, and <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) is set appropriately.</p> <h2>ERRORS</h2>
<p># podchecker warns about duplicate link targets for EACCES, EBUSY, ENOENT, # and ENOMEM, but this is a warning that is safe to ignore.</p>
<p><b>aa_is_enabled</b></p>
<dl> 
<dt><b>ENOSYS</b></dt> 
<dd>AppArmor extensions to the system are not available.</dd> 
<dt><b>ECANCELED</b></dt> 
<dd>AppArmor is available on the system but has been disabled at boot.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>AppArmor is available but only via private interfaces.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>AppArmor is available (and maybe even enforcing policy) but the interface is not available.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory was available.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Did not have sufficient permissions to determine if AppArmor is enabled.</dd> 
<dt><b>EACCES</b></dt> 
<dd>Did not have sufficient permissions to determine if AppArmor is enabled.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>AppArmor is enabled but does not have access to shared interfaces, and only private interfaces are available.</dd>
</dl>
<p><b>aa_find_mountpoint</b></p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory was available.</dd> 
<dt><b>EACCES</b></dt> 
<dd>Access to the required paths was denied.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The apparmor filesystem mount could not be found</dd>
</dl> <h2>BUGS</h2>
<p>None known. If you find any, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-apparmor/">apparmor</a></b>(7), <b><a href="/docs/linux/man/5-apparmor-d/">apparmor.d</a></b>(5), <b><a href="/docs/linux/man/8-apparmor_parser/">apparmor_parser</a></b>(8), and &lt;https://wiki.apparmor.net&gt;.</p>
