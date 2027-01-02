---
title: "xpainfo(1)"
name: "xpainfo"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpainfo/"
description: "xpainfo – send short message to one or more XPA servers"
---

<p><b>xpainfo - send short message to one or more XPA servers</b></p> <h2>SYNOPSIS</h2>
<pre><code>xpainfo [-h] [-i nsinet] [-m method] [-n] [-s] [-t sval,lval] [-u users] &lt;template|host:port&gt; [paramlist]</code></pre><h2>OPTIONS</h2>
<pre>  -h            print help message
  -i            access XPA point on different machine (override XPA_NSINET)
  -m            override XPA_METHOD environment variable
  -n            don't wait for the status message after server completes
  -s            enter server mode
  -t [s,l]      set short and long timeouts (override XPA_[SHORT,LONG]_TIMEOUT)
  -u [users]    XPA points can be from specified users (override XPA_NSUSERS)
  --version     display version and exit
</pre> <h2>DESCRIPTION</h2>
<p>Info will be sent to access points matching the template or host:port. A set of qualifying parameters can be appended.</p>
<p><b>Examples:</b></p>

<pre>  csh&gt; xpainfo IMAGE ds9 image
</pre> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
