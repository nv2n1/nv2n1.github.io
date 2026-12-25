---

title: "getprogname(3)"
name: "getprogname"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getprogname/"
description: "getprogname, setprogname – get and set program name"
---

<p><code>getprogname</code>, <code>setprogname</code> – get and set program name</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;stdlib.h&gt; (See libbsd(7)
    for include usage.)
  
  const char *
  
  getprogname(void);
void
  
  setprogname(const
    char *progname);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>getprogname</code>() returns a string with the current program name, excluding any directory component. The function will return <code>NULL</code> if it was unable to get the program name from any known source.</p>
<p>The <code>setprogname</code>() function sets the current program name, stripping any directory component prefix. The function will keep a reference to the passed string pointer, so it must not be freed or modified while these functions might be called.</p>
<p>The implementations on most BSDs will try to initialize the program name at program startup time, and <code>libbsd</code> will try to infer it from various known sources depending on the target system. But it is not a portable assumption that the program name will be set without calling <code>setprogname</code>(), so portable programs should always call it after starting up.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-setproctitle/">setproctitle</a>(3bsd).</p> <h2>HISTORY</h2>
<p>The <code>setprogname</code>() and <code>getprogname</code>() functions first appeared in NetBSD 1.6, FreeBSD 4.4, DragonFly 2.1 and OpenBSD 5.4.</p>
