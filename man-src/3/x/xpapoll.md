---
title: "xpapoll(3)"
name: "xpapoll"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpapoll/"
description: "XPAPoll – execute existing XPA requests"
---

<p><b>XPAPoll - execute existing XPA requests</b></p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;xpa.h&gt;
  int XPAPoll(int msec, int maxreq);</code></pre><h2>DESCRIPTION</h2>
<p>It is sometimes desirable to implement a polling loop, i.e., where one checks for and processes XPA requests without blocking. For this situation, use the <i>XPAPoll()</i> routine:</p>

<pre>  XPAPoll(int msec, int maxreq);
</pre>
<p>The <i>XPAPoll()</i> routine will perform <i>XPAAddSelect()</i> and <i>select()</i>, but with a timeout specified in millisecs by the msec argument. If one or more XPA requests are made before the timeout expires, the <i>XPAProcessSelect()</i> routine is called to process those requests. The maxreq value determines how many requests will be processed: if maxreq &lt; 0, then no events are processed, but instead, the return value indicates the number of events that are pending. If maxreq == 0, then all currently pending requests will be processed. Otherwise, up to maxreq requests will be processed. (The most usual values for maxreq are 0 to process all requests and 1 to process one request).</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
