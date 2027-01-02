---
title: "xpaatexit(3)"
name: "xpaatexit"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpaatexit/"
description: "XPAAtExit – install exit handler"
---

<p><b>XPAAtExit - install exit handler</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  void XPAAtExit(void);</code></pre><h2>DESCRIPTION</h2>
<p><i>XPAAtExit()</i> will install an exit handler using <i>atexit()</i> to run XPAFree on all XPA access points. This might be useful in cases where Unix sockets are being used: if an explicit call to <i>XPAFree()</i> is not made by the program, the Unix socket file will not be deleted immediately without an atexit handler. (NB: this call should not be made in a Tcl/Tk application. Accessing the Tcl native file system after Tcl has shut down all file systems causes the Tcl/Tl program to crash).</p>
