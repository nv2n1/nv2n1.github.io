---
title: "nfnl_osf(8)"
name: "nfnl_osf"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfnl_osf/"
description: "nfnl_osf – OS fingerprint loader utility"
---

<p>nfnl_osf – OS fingerprint loader utility</p> <h2>SYNOPSIS</h2>
<pre><code>nfnl_osf -f fingerprints [ -d ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nfnl_osf</b> utility allows one to load a set of operating system signatures into the kernel for later matching against using iptables' <b>osf</b> match.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> fingerprints</i></dt> 
<dd>Read signatures from file <i>fingerprints</i>.  </dd> 
<dt><b>-d</b></dt> 
<dd>Instead of adding the signatures from <i>fingerprints</i> into the kernel, remove them.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command succeeded, otherwise a negative return code indicates the type of error which happened:</p>

<dl> 
<dt><b>-1</b></dt> 
<dd>Illegal arguments passed, fingerprints file not readable or failure in netlink communication.  </dd> 
<dt><b>-ENOENT</b></dt> 
<dd>Fingerprints file not specified.  </dd> 
<dt><b>-EINVAL</b></dt> 
<dd>Netlink handle initialization failed or fingerprints file format invalid.  </dd>
</dl> <h2>FILES</h2>
<p>An up to date set of operating system signatures can be downloaded from http://www.openbsd.org/cgi-bin/cvsweb/src/etc/pf.os .</p>
 <h2>SEE ALSO</h2>
<p>The description of <b>osf</b> match in <b><a href="/docs/linux/man/8-iptables-extensions/">iptables-extensions</a></b>(8) contains further information about the topic as well as example <b>nfnl_osf</b> invocations.</p>
