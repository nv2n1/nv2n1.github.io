---
title: "xpacleanup(3)"
name: "xpacleanup"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpacleanup/"
description: "XPACleanup – release reserved XPA memory"
---

<p><b>XPACleanup - release reserved XPA memory</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  void XPACleanup(void);</code></pre><h2>DESCRIPTION</h2>
<p>When XPA is initialized, it allocates a small amount of memory for the access control list, temp directory path, and reserved commands. This memory is found by valgrind to be &quot;still reachable&quot;, meaning that &quot;your program didn't free some memory it could have&quot;. Calling the <i>XPACleanup()</i> routine before exiting the program will free this memory and make valgrind happy.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
