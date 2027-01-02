---
title: "ceph-info(1)"
name: "ceph-info"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ceph-info/"
description: "ceph-info – show Ceph cluster information as a website."
---

<p>ceph-info – show Ceph cluster information as a website.</p> <h2>SYNOPSIS</h2>
<pre><code>ceph-info</code></pre><h2>DESCRIPTION</h2>
<p>When operating large, central storage systems the trust of the users that their data is always safe is paramount. Specifically in the enterprise environment, gaining trust from the users to save their data on your Ceph cluster (which is &quot;just&quot; SDS) can be achieved with technical transparency.</p>
<p>The ceph-info program shows Ceph cluster information as a website where anyone interested can observe the clusters health and action transparently, without requireing Ceph specific knowledge or access privileges.</p>
<p>For the system administrators it provides a neat &quot;one page&quot; overview of all essential health information of the cluster, rather than to do the same commands over the command line.</p>
<p>The info page is by default visible on http://localhost/ceph-info</p> <h2>OPTIONS</h2>
<p>The ceph-info program has no options.</p> <h2>FILES</h2>
<p>The following files are used:</p>
<p><b>/etc/open-infrastructure/ceph-tools.conf</b></p>
<p>Configuration file.</p>
<p><b>/var/cache/open-infrastructure/ceph-info/</b>.txt*</p>
<p>Ceph cluster information dumps.</p>
<p><b>/usr/share/open-infrastructure/ceph-info/web</b></p>
<p>ceph-info document root.</p> <h2>SEE ALSO</h2>
<p>storage-tools(7).</p> <h2>HOMEPAGE</h2>
<p>More information about storage-tools and the Open Infrastructure project can be found on the homepage at https://open-infrastructure.net.</p> <h2>CONTACT</h2>
<p>Bug reports, feature requests, help, patches, support and everything else are welcome on the Open Infrastructure Software Mailing List &lt;software@lists.open-infrastructure.net&gt;.</p>
<p>Debian specific bugs can also be reported in the Debian Bug Tracking System at https://bugs.debian.org.</p> <h2>AUTHORS</h2>
<p>storage-tools was written by Daniel Baumann &lt;daniel.baumann@open-infrastructure.net&gt;.</p>
