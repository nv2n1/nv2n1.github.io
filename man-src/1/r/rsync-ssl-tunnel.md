---
title: "rsync-ssl-tunnel(1)"
name: "rsync-ssl-tunnel"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsync-ssl-tunnel/"
description: "rsync-ssl-tunnel – Allows rsync to tunnel over TLS"
---

<p>rsync-ssl-tunnel – Allows rsync to tunnel over TLS</p> <h2>SYNOPSIS</h2>
<pre><code>rsync-ssl-tunnel</code></pre><h2>DESCRIPTION</h2>
<p><b>rsync-ssl-tunnel</b> is part of the ftpsync suite for mirroring Debian and Debian-like repositories of packages. As there are way too many mirrors of Debian to populate them all from the machine that generates the archive (“ftp-master”), mirrors are organized in a tree-shaped hierarchy. Thus, every mirror has exactly one upstream from which it syncs, and each mirror can have any number of downstreams which in turn sync from it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>The CA path for certificate verification</dd>
</dl> <p>Default: <b>/etc/ssl/certs</b></p> <dl> 
<dt><b>-m</b></dt> 
<dd>The method used to connect to the remote host.</dd>
</dl> <p>Default: <b>stunnel</b></p> <dl> 
<dt><b>-p</b></dt> 
<dd>The port used to connect to the remote host.</dd>
</dl> <p>Default: <b>1873</b></p> <h2>EXAMPLE</h2>
<p>Example use with rsync:</p>
<p>rsync -e rsync-ssl-tunnel</p> <h2>SEE ALSO</h2>
<p><b>ftpsync</b>(1) +</p> <h2>AUTHORS</h2>
<p>Debian mirror team.</p>
