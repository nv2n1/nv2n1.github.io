---
title: "dqcache-makekey(8)"
name: "dqcache-makekey"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dqcache-makekey/"
description: "dqcache-makekey – make DNSCurve secret-key for dqcache"
---

<p>dqcache-makekey – make DNSCurve secret-key for dqcache</p> <h2>SYNOPSIS</h2>
<pre><code>dqcache-makekey</code></pre><h2>DESCRIPTION</h2>
<p><b>dqcache-makekey</b> creates secret-key (in hex format) for dqcache</p> <h2>EXAMPLE</h2>
<pre>(
  cd /etc/dqcache/env/
  umask 077
  dqcache-makekey &gt; SECRETKEY.tmp
  mv -f SECRETKEY.tmp SECRETKEY
)</pre> <h2>SEE ALSO</h2>
<p><b>dqcache</b>(8)</p>

<pre>https://mojzis.com/software/dq
https://dnscurve.org/</pre>
