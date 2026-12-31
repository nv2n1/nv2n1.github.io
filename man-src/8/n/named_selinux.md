---
title: "named_selinux(8)"
name: "named_selinux"
section: "8"
letter: "n"
url: "/docs/linux/man/8-named_selinux/"
description: "named_selinux – Security Enhanced Linux Policy for the Internet Name server (named) daemon"
---

<p>named_selinux – Security Enhanced Linux Policy for the Internet Name server (named) daemon</p> <h2>DESCRIPTION</h2>
<p>Security-Enhanced Linux secures the named server via flexible mandatory access control.</p> <h2>BOOLEANS</h2>
<p>SELinux policy is customizable based on least access required. So by default SELinux policy does not allow named to write master zone files. If you want to have named update the master zone files you need to set the named_write_master_zones boolean.</p>
<pre>setsebool -P named_write_master_zones 1
</pre>
<p>system-config-selinux is a GUI tool available to customize SELinux policy settings.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-selinux/">selinux</a>(8), <a href="/docs/linux/man/8-named/">named</a>(8), <a href="/docs/linux/man/1-chcon/">chcon</a>(1), <a href="/docs/linux/man/8-setsebool/">setsebool</a>(8)</p>
