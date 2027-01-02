---
title: "xpaserver(3)"
name: "xpaserver"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpaserver/"
description: "XPAServer – The XPA Server-side Programming Interface"
---

<p><b>XPAServer - The XPA Server-side Programming Interface</b></p> <h2>SYNOPSIS</h2>
<pre><code>A description of the XPA server-side programming interface.</code></pre><h2>DESCRIPTION</h2>
<p><b>Introduction to XPA Server Programming</b></p>
<p>Creating an XPA server is easy: you generally only need to call the <i>XPANew()</i> subroutine to define a named XPA access point and set up the send and receive callback routines. You then enter an event loop such as <i>XPAMainLoop()</i> to field XPA requests.</p>

<pre>  #include &lt;xpa.h&gt;
  XPA XPANew(char *class, char *name, char *help,
      int (*send_callback)(), void *send_data, char *send_mode,
      int (*rec_callback)(),  void *rec_data,  char *rec_mode);
  XPA XPACmdNew(char *class, char *name);
  XPACmd XPACmdAdd(XPA xpa,
         char *name, char *help,
         int (*send_callback)(), void *send_data, char *send_mode,
         int (*rec_callback)(),  void *rec_data,  char *rec_mode);
  void XPACmdDel(XPA xpa, XPACmd cmd);
  XPA XPAInfoNew(char *class, char *name,
      int (*info_callback)(), void *info_data, char *info_mode);
  int XPAFree(XPA xpa);
  void XPAMainLoop(void);
  int XPAPoll(int msec, int maxreq);
  void XPAAtExit(void);
  void XPACleanup(void);
</pre>
<p><b>Introduction</b></p>
<p>To use the XPA application programming interface, a software developer generally will include the xpa.h definitions file:</p>

<pre>  #include &lt;xpa.h&gt;
</pre>
<p>in the software module that defines or accesses an XPA access point, and then will link against the libxpa.a library:</p>

<pre>  gcc -o foo foo.c libxpa.a
</pre>
<p>XPA has been compiled using both C and C++ compilers.</p>
<p>A server program generally defines an XPA access point by calling the <i>XPANew()</i> routine and specifies &quot;send&quot; and/or &quot;receive&quot; callback procedures to be executed by the program when an external process either sends data or commands to this access point or requests data or information from this access point. A program also can define several sub-commands for a single access point by calling <i>XPACmdNew()</i> and <i>XPACmdAdd()</i> instead. Having defined one or more public access points in this way, an XPA server program enters its usual event loop (or uses the standard XPA event loop).</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
