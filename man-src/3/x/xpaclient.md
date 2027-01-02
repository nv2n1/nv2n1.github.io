---
title: "xpaclient(3)"
name: "xpaclient"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpaclient/"
description: "XPAClient – The XPA Client-side Programming Interface"
---

<p><b>XPAClient - The XPA Client-side Programming Interface</b></p> <h2>SYNOPSIS</h2>
<pre><code>A description of the XPA client-side programming interface.</code></pre><h2>DESCRIPTION</h2>
<p><b>Introduction to XPA Client Programming</b></p>
<p>Sending/receiving data to/from an XPA access point is easy: you generally only need to call the <i>XPAGet()</i> or <i>XPASet()</i> subroutines.</p>

<pre>  #include &lt;xpa.h&gt;
  int XPAGet(XPA xpa,
      char *template, char *paramlist, char *mode,
      char **bufs, size_t *lens, char **names, char **messages, int n);
  int XPASet(XPA xpa,
      char *template, char *paramlist, char *mode,
      char *buf, size_t len, char **names, char **messages, int n);
  int XPAInfo(XPA xpa,
      char *template, char *paramlist, char *mode,
      char **names, char **messages, int n);
  int XPAAccess(XPA xpa,
      char *template, char *paramlist, char *mode,
      char **names, char **messages, int n);
  int XPAGetFd(XPA xpa,
      char *template, char *paramlist, char *mode,
      int *fds, char **names, char **messages, int n);
  int XPASetFd(XPA xpa,
      char *template, char *paramlist, char *mode,
      int fd, char **names, char **messages, int n);
  XPA XPAOpen(char *mode);
  void XPAClose(XPA xpa);
  int XPANSLookup(XPA xpa,
      char *template, char *type,
      char ***classes, char ***names, char ***methods, char ***infos);
</pre>
<p><b>Introduction</b></p>
<p>To use the XPA application programming interface, a software developer generally will include the xpa.h definitions file:</p>

<pre>  #include &lt;xpa.h&gt;
</pre>
<p>in the software module that defines or accesses an XPA access point and then will link against the libxpa.a library:</p>

<pre>  gcc -o foo foo.c libxpa.a
</pre>
<p>XPA has been compiled using both C and C++ compilers.</p>
<p>Client communication with XPA public access points generally is accomplished using <i>XPAGet()</i> or <i>XPASet()</i> within a program (or xpaget and xpaset at the command line). Both routines require specification of the name of the access point. If a template is used to specify the access point name (e.g., &quot;ds9*&quot;), then communication will take place with all servers matching that template.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
