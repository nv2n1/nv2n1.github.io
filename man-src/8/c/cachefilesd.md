---
title: "cachefilesd(8)"
name: "cachefilesd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cachefilesd/"
description: "cachefilesd – CacheFiles userspace management daemon"
---

<p>cachefilesd – CacheFiles userspace management daemon</p> <h2>SYNOPSIS</h2>
<pre><code>cachefilesd [-d]* [-s] [-n] [-N] [-f &lt;configfile&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cachefilesd</b> daemon manages the cache data store that is used by network filesystems such a AFS and NFS to cache data locally on disk.</p>
<p>The README file should be read before attempting to configure this facility:</p>
<dl> 
 
<dd>/usr/share/doc/cachefilesd/README</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Turn on debugging mode (message written to stderr).</dd> 
<dt><b>-s</b></dt> 
<dd>Don't use syslog.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't daemonise.</dd> 
<dt><b>-N</b></dt> 
<dd>Disable culling and scanning to fill the cull table.</dd> 
<dt><b>-p &lt;pidfile&gt;</b></dt> 
<dd>Use an alternate PID file to /var/run/cachefilesd.pid.</dd> 
<dt><b>-f &lt;configfile&gt;</b></dt> 
<dd>Read the alternate configuration files.</dd>
</dl> <h2>FILES</h2>
<p><b>/etc/cachefilesd.conf</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-cachefilesd-conf/">cachefilesd.conf</a></b>(5), /usr/share/doc/cachefilesd/README</p> <h2>AUTHORS</h2>
<p>David Howells &lt;dhowells@redhat.com&gt;</p>
