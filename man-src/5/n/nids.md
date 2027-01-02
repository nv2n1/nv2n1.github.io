---
title: "nids(5)"
name: "nids"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nids/"
description: "/etc/nids – The static lookup table for Lustre NIDs"
---

<p>/etc/nids – The static lookup table for Lustre NIDs</p> <h2>SYNOPSIS</h2>
<pre><code>The static lookup table for Lustre NIDs</code></pre><h2>DESCRIPTION</h2>
<p>The nids file maps host names to NIDs and vice-versa.</p> <h2>FORMAT</h2>
<p>Comments beginning with a hash (#) are ignored. Each line represents one host and includes the following information separated by white space:</p>
<dl> 
<dt><i>HOSTNAME</i></dt> 
<dd>The primary hostname of the node, e.g. <i>uname -n</i>.</dd> 
<dt><i>PRIMARY_NID</i></dt> 
<dd>The primary NID of the node.</dd> 
<dt><i>OTHER_NID</i> ...</dt> 
<dd>Any additional NIDs.</dd>
</dl> <h2>FILES</h2>
<p>/etc/nids</p> <h2>EXAMPLES</h2>
<pre>## Tycho
tycho-mds1 172.16.2.200@tcp 172.16.10.200@tcp
tycho1     172.16.2.1@tcp   172.16.10.1@tcp
tycho2     172.16.2.2@tcp   172.16.10.2@tcp
tycho3     172.16.2.3@tcp   172.16.10.3@tcp
tycho4     172.16.2.4@tcp   172.16.10.4@tcp
tycho5     172.16.2.5@tcp   172.16.10.5@tcp
tycho6     172.16.2.6@tcp   172.16.10.6@tcp
tycho7     172.16.2.7@tcp   172.16.10.7@tcp
tycho8     172.16.2.8@tcp   172.16.10.8@tcp
</pre> <h2>AVAILABILITY</h2>
<p><b>/etc/nids</b> is part of the <b>lustre</b>(7) filesystem package since release 2.3.0</p>
