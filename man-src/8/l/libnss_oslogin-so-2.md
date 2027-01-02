---
title: "libnss_oslogin.so.2(8)"
name: "libnss_oslogin-so-2"
section: "8"
letter: "l"
url: "/docs/linux/man/8-libnss_oslogin-so-2/"
description: "nss-oslogin, libnss_oslogin.so.2 – UNIX implementation for OS Login Users and Groups."
---

<p>nss-oslogin, libnss_oslogin.so.2 – UNIX implementation for OS Login Users and Groups.</p>
 <h2>SYNOPSIS</h2>
<pre><code>libnss_oslogin.so.2</code></pre><h2>DESCRIPTION</h2>
<p><b>nss-oslogin</b> is a plug-in module for the GNU Name Service Switch (NSS) functionality of the GNU C Library (<b>glibc</b>). This module provides UNIX name resolution for users and groups configured through the <i>Google Cloud OS Login</i> system. The &quot;passwd&quot;, &quot;group&quot;, and &quot;initgroups&quot; services are supported by this module.</p>
<p>To use the NSS module, add &quot;oslogin&quot; to the appropriate service lines in nsswitch.conf. It is recommended to place &quot;oslogin&quot; as the last entry for each service.</p>
 <h2>NOTES</h2>
<p>Documentation for the Google Cloud OS Login service is available online at <a href="https://cloud.google.com/compute/docs/oslogin">https://cloud.google.com/compute/docs/oslogin</a></p>
 <h2>SEE ALSO</h2>
<p><b>nss-cache-oslogin</b>(8), <b><a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a></b>(5), <b><a href="/docs/linux/man/5-nss/">nss</a></b>(5), <b><a href="/docs/linux/man/1-getent/">getent</a></b>(1), <b><a href="/docs/linux/man/3-initgroups/">initgroups</a></b>(3)</p>
