---
title: "getlogin(2)"
name: "getlogin"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getlogin/"
description: "getlogin, getlogin_r, setlogin – get/set login name"
---

<p><code>getlogin</code>, <code>getlogin_r</code>, <code>setlogin</code> – get/set login name</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
char *
getlogin(void);
#include &lt;sys/param.h&gt;
int
getlogin_r(char *name, size_t len);
int
setlogin(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>getlogin</code>() routine returns the login name of the user associated with the current session, as previously set by <code>setlogin</code>(). The name is normally associated with a login shell at the time a session is created, and is inherited by all processes descended from the login shell. (This is true even if some of those processes assume another user ID, for example when <a href="/docs/linux/man/1-su/">su</a>(1) is used).</p>
<p>The <code>getlogin_r</code>() function provides the same service as <code>getlogin</code>() except the caller must provide the buffer <var>name</var> with length <var>len</var> bytes to hold the result. The buffer should be at least <code>MAXLOGNAME</code> bytes in length.</p>
<p>The <code>setlogin</code>() system call sets the login name of the user associated with the current session to <var>name</var>. This system call is restricted to the super-user, and is normally used only when a new session is being created on behalf of the named user (for example, at login time, or when a remote shell is invoked).</p>
<p><i>NOTE</i>: There is only one login name per session.</p>
<p>It is <i>CRITICALLY</i> important to ensure that <code>setlogin</code>() is only ever called after the process has taken adequate steps to ensure that it is detached from its parent's session. Making a <code>setsid</code>() system call is the <i>ONLY</i> way to do this. The <a href="/docs/linux/man/3-daemon/">daemon</a>(3) function calls <code>setsid</code>() which is an ideal way of detaching from a controlling terminal and forking into the background.</p>
<p>In particular, doing a <code>ioctl</code>(<var>ttyfd</var>, <var>TIOCNOTTY</var>, <var>...</var>) or <code>setpgrp</code>(<var>...</var>) is <i>NOT</i> sufficient.</p>
<p>Once a parent process does a <code>setsid</code>() system call, it is acceptable for some child of that process to then do a <code>setlogin</code>() even though it is not the session leader, but beware that ALL processes in the session will change their login name at the same time, even the parent.</p>
<p>This is not the same as the traditional UNIX behavior of inheriting privilege.</p>
<p>Since the <code>setlogin</code>() system call is restricted to the super-user, it is assumed that (like all other privileged programs) the programmer has taken adequate precautions to prevent security violations.</p> <h2>RETURN VALUES</h2>
<p>If a call to <code>getlogin</code>() succeeds, it returns a pointer to a null-terminated string in a static buffer, or <code>NULL</code> if the name has not been set. The <code>getlogin_r</code>() function returns zero if successful, or the error number upon failure.</p>
<p> <br/> The <code>setlogin</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The following errors may be returned by these calls:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>name</var> argument gave an invalid address.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>name</var> argument pointed to a string that was too long. Login names are limited to <code>MAXLOGNAME</code> (from <code>&lt;sys/param.h&gt;</code>) characters, currently 33 including null.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The caller tried to set the login name and was not the super-user.</dd> 
<dt>[<code>ERANGE</code>]</dt> 
<dd>The size of the buffer is smaller than the result to be returned.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-setsid/">setsid</a>(2), <a href="/docs/linux/man/3-daemon/">daemon</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>getlogin</code>() system call and the <code>getlogin_r</code>() function conform to ISO/IEC 9945-1:1996 (“POSIX.1”).</p> <h2>HISTORY</h2>
<p>The <code>getlogin</code>() system call first appeared in 4.4BSD. The return value of <code>getlogin_r</code>() was changed from earlier versions of FreeBSD to be conformant with ISO/IEC 9945-1:1996 (“POSIX.1”).</p> <h2>BUGS</h2>
<p>In earlier versions of the system, <code>getlogin</code>() failed unless the process was associated with a login terminal. The current implementation (using <code>setlogin</code>()) allows getlogin to succeed even when the process has no controlling terminal. In earlier versions of the system, the value returned by <code>getlogin</code>() could not be trusted without checking the user ID. Portable programs should probably still make this check.</p>
