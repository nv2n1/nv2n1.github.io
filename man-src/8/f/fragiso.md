---
title: "fragiso(8)"
name: "fragiso"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fragiso/"
description: "fragiso – split rpm packages from an iso and reassemble the iso later on"
---

<p>fragiso – split rpm packages from an iso and reassemble the iso later on</p>
 <h2>SYNOPSIS</h2>
<pre><code>fragiso make iso fiso
fragiso list fiso
fragiso fill [-m] fiso iso</code></pre><h2>DESCRIPTION</h2>
<p>fragiso can be used to convert an iso file into a fragment file, which is a list describing all of the rpms on the iso and a data chunk containing everything but the rpms. It is used by <b>drpmsync</b> when an iso needs to be transferred. The idea is that often the rpms on the iso are already available on the destination host, so it saves bandwidth to first transfer the fragmented iso, copy the locally available rpms, transfer the unavailable rpms and reassemble the iso file.</p>
<p><b>fragiso</b> <b>make</b> converts the iso into the fragment iso, <b>fragiso</b> <b>list</b> can be used to extract the rpm information. This information consists of the offset and length of all rpms and the lead/signature header md5sum plus the header/payload md5sum. To reassemble the iso one has to copy the rpms at the right offset into a new file and then use <b>fragiso</b> <b>fill</b> later on to provide all data not contained in the rpms. The <b>-m</b> option tells fragiso to print the resulting md5sum of the iso to stdout. It can be used for verification purposes.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-drpmsync/">drpmsync</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
