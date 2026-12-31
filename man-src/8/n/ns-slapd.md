---
title: "ns-slapd(8)"
name: "ns-slapd"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ns-slapd/"
description: "ns‐slapd – The main Directory Server daemon"
---

<p>ns‐slapd – The main Directory Server daemon</p> <h2>SYNOPSIS</h2>
<pre><code>ns-slapd -D configdir [-d debuglevel] [-i pidlogfile] [-v] [-V]</code></pre><h2>DESCRIPTION</h2>
<p>ns‐slapd launches the LDAP Directory Server</p> <h2>OPTIONS</h2>
<p>A summary of options is included below:</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-D configdir</b></dt> 
<dd>Specifies the configuration directory pointing at the instance to be started (e.g. /etc/dirsrv/slapd‐localhost)</dd> 
<dt><b>-d debuglevel</b></dt> 
<dd>Specifies the debuglevel to be used</dd> 
<dt><b>-i pidlogfile</b></dt> 
<dd>Specifies file where the pid of the process will be stored</dd>
</dl> <h2>AUTHOR</h2>
<p>ns-slapd was written by the 389 Project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/389ds/389-ds-base/issues/new</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001 Sun Microsystems, Inc. Used by permission. <br/> Copyright © 2017 Red Hat, Inc. <br/> This manual page was written by Michele Baldessari &lt;michele@pupazzo.org&gt;, for the Debian project (but may be used by others). <br/> This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug‐in distribution.</p>
