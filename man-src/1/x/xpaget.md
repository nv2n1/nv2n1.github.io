---
title: "xpaget(1)"
name: "xpaget"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpaget/"
description: "xpaget – retrieve data from one or more XPA servers"
---

<p><b>xpaget - retrieve data from one or more XPA servers</b></p> <h2>SYNOPSIS</h2>
<pre><code>xpaget [-h] [-i nsinet] [-m method] [-s] [-t sval,lval] [-u users] &lt;template|host:port&gt; [paramlist]</code></pre><h2>OPTIONS</h2>
<pre>  -h            print help message
  -i            access XPA point on different machine (override XPA_NSINET)
  -m            override XPA_METHOD environment variable
  -n            don't wait for the status message after server completes
  -s            enter server mode
  -t [s,l]      set short and long timeouts (override XPA_[SHORT,LONG]_TIMEOUT)
  -u [users]    XPA points can be from specified users (override XPA_NSUSERS)
  --version     display version and exit
</pre> <h2>DESCRIPTION</h2>
<p>Data will be retrieved from access points matching the template or host:port. A set of qualifying parameters can be appended.</p>
<p><b>Examples:</b></p>

<pre>  csh&gt; xpaget ds9 images
  csh&gt; xpaget myhost.harvard.edu:12345
</pre> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
