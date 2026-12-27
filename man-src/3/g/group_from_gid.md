---
title: "group_from_gid(3)"
name: "group_from_gid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-group_from_gid/"
description: "user_from_uid, uid_from_user, group_from_gid, gid_from_group – cache password and group entries"
---

<p><code>user_from_uid</code>, <code>uid_from_user</code>, <code>group_from_gid</code>, <code>gid_from_group</code> – cache password and group entries</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pwd.h&gt; (See libbsd(7) for include usage.)
int
uid_from_user(const char *name, uid_t *uid);
const char *
user_from_uid(uid_t uid, int nouser);
#include &lt;grp.h&gt;
int
gid_from_group(const char *name, gid_t *gid);
const char *
group_from_gid(gid_t gid, int nogroup);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>user_from_uid</code>() function returns the user name associated with the argument <var>uid</var>. The user name is cached so that multiple calls with the same <var>uid</var> do not require additional calls to <a href="/docs/linux/man/3-getpwuid/">getpwuid</a>(3). If there is no user associated with the <var>uid</var>, a pointer is returned to a string representation of the <var>uid</var>, unless the argument <var>nouser</var> is non-zero, in which case a null pointer is returned.</p>
<p>The <code>uid_from_user</code>() function returns the user ID associated with the argument <var>name</var>. The user ID is cached so that multiple calls with the same <var>name</var> do not require additional calls to <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3). If there is no user ID associated with the <var>name</var>, the <code>uid_from_user</code>() function returns -1; otherwise it stores the user ID at the location pointed to by <var>uid</var> and returns 0.</p>
<p>The <code>group_from_gid</code>() function returns the group name associated with the argument <var>gid</var>. The group name is cached so that multiple calls with the same <var>gid</var> do not require additional calls to <a href="/docs/linux/man/3-getgrgid/">getgrgid</a>(3). If there is no group associated with the <var>gid</var>, a pointer is returned to a string representation of the <var>gid</var>, unless the argument <var>nogroup</var> is non-zero, in which case a null pointer is returned.</p>
<p>The <code>gid_from_group</code>() function returns the group ID associated with the argument <var>name</var>. The group ID is cached so that multiple calls with the same <var>name</var> do not require additional calls to <a href="/docs/linux/man/3-getgrnam/">getgrnam</a>(3). If there is no group ID associated with the <var>name</var>, the <code>gid_from_group</code>() function returns -1; otherwise it stores the group ID at the location pointed to by <var>gid</var> and returns 0.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-getgrgid/">getgrgid</a>(3), <a href="/docs/linux/man/3-getpwuid/">getpwuid</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>user_from_uid</code>() and <code>group_from_gid</code>() functions first appeared in 4.4BSD.</p>
<p>The <code>uid_from_user</code>() and <code>gid_from_group</code>() functions first appeared in NetBSD 1.4 and OpenBSD 6.4.</p>
