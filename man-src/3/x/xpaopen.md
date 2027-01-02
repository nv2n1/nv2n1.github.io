---
title: "xpaopen(3)"
name: "xpaopen"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpaopen/"
description: "XPAOpen – allocate a persistent client handle"
---

<p><b>XPAOpen - allocate a persistent client handle</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  XPA XPAOpen(char *mode);</code></pre><h2>DESCRIPTION</h2>
<p><i>XPAOpen()</i> allocates a persistent XPA struct that can be used with calls to <i>XPAGet()</i>, <i>XPASet()</i>, <i>XPAInfo()</i>, <i>XPAGetFd()</i>, and <i>XPASetFd()</i>. Persistence means that a connection to an XPA server is not closed when one of the above calls is completed but will be re-used on successive calls. Using <i>XPAOpen()</i> therefore saves the time it takes to connect to a server, which could be significant with slow connections or if there will be a large number of exchanges with a given access point. The mode argument currently is ignored (&quot;reserved for future use&quot;).</p>
<p>An XPA struct is returned if <i>XPAOpen()</i> was successful; otherwise NULL is returned. This returned struct can be passed as the first argument to <i>XPAGet()</i>, etc. Those calls will update the list of active XPA connections. Already connected servers (from a previous call) are left connected and new servers also will be connected. Old servers (from a previous call) that are no longer needed are disconnected. The connected servers will remain connected when the next call to <i>XPAGet()</i> is made and connections are once again updated.</p>
<p><b>Example:</b></p>

<pre> #include &lt;xpa.h&gt;
  XPA xpa;
  xpa = XPAOpen(NULL);
</pre> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
