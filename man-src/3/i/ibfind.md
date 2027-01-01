---
title: "ibfind(3)"
name: "ibfind"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibfind/"
description: "ibfind – open a board or device (board or device)"
---

<p>ibfind – open a board or device (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibfind(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>ibfind() returns a board or device descriptor based on the information found in the configuration file. To suppress error messages printed to stderr by ibfind() set the evironment variable IB_NO_ERROR before calling the routine. It is not required to use ibfind(), since device descriptors can be obtained with ibdev() and the 'board index' (minor number in the configuration file) can be used directly as a board descriptor.</p> <h2>RETURN VALUE</h2>
<p>If sucessful, returns a (non-negative) board or device descriptor. On failure, -1 is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
