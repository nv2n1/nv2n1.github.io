---
title: "revnetgroup(8)"
name: "revnetgroup"
section: "8"
letter: "r"
url: "/docs/linux/man/8-revnetgroup/"
description: "revnetgroup – generate reverse netgroup data"
---

<p>revnetgroup – generate reverse netgroup data</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/yp/revnetgroup [-u | -h]</code></pre><h2>DESCRIPTION</h2>
<p><b>Revnetgroup</b> processes the standard input in <b><a href="/docs/linux/man/5-netgroup/">netgroup</a></b>(5) format into what is called <i>reverse netgroup</i> form. That is, where the original file shows netgroup memberships in terms of which members reside in a particular group, the reverse netgroup format specifies what groups are associated with a particular member. This information is used to generate the netgroup.byuser and netgroup.byhosts NIS maps. These reverse netgroup maps are used to help speed up netgroup lookups, particularly for the <b>innetgr()</b> library function.</p>
<p>The <b>revnetgroup</b> command prints its results on the standard output. It is usually called only by /var/yp/Makefile when rebuilding the NIS netgroup maps.</p> <h2>OPTIONS</h2>
<p><b>-u</b></p>
<p>Generate netgroup.byuser output; only username information in the original netgroup file is processed.</p>
<p><b>-h</b></p>
<p>Generate netgroup.byhost output; only hostname information in the original netgroup file is processed.</p> <h2>FILES</h2>
<p>/var/yp/Makefile</p>
<p>The Makefile to build the NIS databases.</p>
<p>/etc/netgroup</p>
<p>The default netgroup database file. This file is most often found only on the NIS master server.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getnetgrent/">getnetgrent</a></b>(3), <b><a href="/docs/linux/man/5-netgroup/">netgroup</a></b>(5),</p> <h2>AUTHOR</h2>
<p><b>revnetgroup</b> was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
