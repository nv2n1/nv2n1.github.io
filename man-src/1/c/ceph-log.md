---
title: "ceph-log(1)"
name: "ceph-log"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ceph-log/"
description: "ceph-log – store Ceph cluster log as a logfile"
---

<p>ceph-log – store Ceph cluster log as a logfile</p> <h2>SYNOPSIS</h2>
<pre><code>ceph-log</code></pre><h2>DESCRIPTION</h2>
<p>When operating a Ceph storage cluster, the command <i>ceph -w</i> let’s the system administrator watch everything that is happening in a ceph cluster, such as the health state of the cluster, any cluster changes and any commands and mounts from clients that are happening.</p>
<p>Unfortunately the <i>ceph -w</i> command is a tool that a system administrator uses for real time information, means there is no history or looking backward what happened at a given time.</p>
<p>The ceph-log program stores the output of <i>ceph -w</i> into a logfile and rotate its. This allows the system administrator to go back and check what exactly happened in detail within a Ceph storage cluster at any given time.</p> <h2>OPTIONS</h2>
<p>The ceph-log program has no options.</p> <h2>FILES</h2>
<p>The following files are used:</p>
<p><b>/etc/open-infrastructure/ceph-tools.conf</b></p>
<p>Configuration file.</p>
<p><b>/var/log/open-infrastructure/ceph-watch.log</b></p>
<p>Ceph cluster logfile.</p> <h2>SEE ALSO</h2>
<p>storage-tools(7).</p> <h2>HOMEPAGE</h2>
<p>More information about storage-tools and the Open Infrastructure project can be found on the homepage at https://open-infrastructure.net.</p> <h2>CONTACT</h2>
<p>Bug reports, feature requests, help, patches, support and everything else are welcome on the Open Infrastructure Software Mailing List &lt;software@lists.open-infrastructure.net&gt;.</p>
<p>Debian specific bugs can also be reported in the Debian Bug Tracking System at https://bugs.debian.org.</p> <h2>AUTHORS</h2>
<p>storage-tools was written by Daniel Baumann &lt;daniel.baumann@open-infrastructure.net&gt;.</p>
