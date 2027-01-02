---
title: "libnss_cache_oslogin.so.2(8)"
name: "libnss_cache_oslogin-so-2"
section: "8"
letter: "l"
url: "/docs/linux/man/8-libnss_cache_oslogin-so-2/"
description: "nss-cache-oslogin, libnss_cache_oslogin.so.2 – UNIX implementation for OS Login Users and Groups with local caching."
---

<p>nss-cache-oslogin, libnss_cache_oslogin.so.2 – UNIX implementation for OS Login Users and Groups with local caching.</p>
 <h2>SYNOPSIS</h2>
<pre><code>libnss_cache_oslogin.so.2</code></pre><h2>DESCRIPTION</h2>
<p><b>nss-cache-oslogin</b> is a plug-in module for the GNU Name Service Switch (NSS) functionality of the GNU C Library (<b>glibc</b>). This module provides UNIX name resolution from a local cache of users and groups configured in the <i>Google Cloud OS Login</i> system. The &quot;passwd&quot; and &quot;group&quot; services are supported by this module.</p>
<p>To use the NSS module, add &quot;cache_oslogin&quot; to the appropriate service lines in nsswitch.conf. It is recommended to place &quot;cache_oslogin&quot; after any system provided modules and before the &quot;oslogin&quot; module, as it is a pass-through cache.</p>
 <h2>FILES</h2>
<dl> 
<dt>/etc/oslogin_passwd.cache</dt> 
<dd>user cache file</dd> 
<dt>/etc/oslogin_group.cache</dt> 
<dd>group cache file  </dd>
</dl> <h2>NOTES</h2>
<p>Documentation for the Google Cloud OS Login service is available online at <a href="https://cloud.google.com/compute/docs/oslogin">https://cloud.google.com/compute/docs/oslogin</a></p>
 <h2>SEE ALSO</h2>
<p><b>nss-oslogin</b>(5), <b><a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a></b>(5), <b><a href="/docs/linux/man/5-nss/">nss</a></b>(5), <b><a href="/docs/linux/man/1-getent/">getent</a></b>(1), <b><a href="/docs/linux/man/3-initgroups/">initgroups</a></b>(3)</p>
