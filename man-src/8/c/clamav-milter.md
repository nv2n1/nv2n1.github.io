---
title: "clamav-milter(8)"
name: "clamav-milter"
section: "8"
letter: "c"
url: "/docs/linux/man/8-clamav-milter/"
description: "clamav-milter – milter compatible mail scanner"
---

<p>clamav-milter – milter compatible mail scanner</p> <h2>SYNOPSIS</h2>
<pre><code>clamav-milter [options]</code></pre><h2>DESCRIPTION</h2>
<p>Clamav-milter is a filter for <b><a href="/docs/linux/man/1-sendmail/">sendmail</a>(1)</b> mail server. It uses a mail scanning engine built into <b><a href="/docs/linux/man/8-clamd/">clamd</a>(8)</b>.</p>
<p>Clamav-milter can use load balancing and fault tolerant techniques to connect to more than one <a href="/docs/linux/man/8-clamd/">clamd</a>(8) server and seamlessly hot-swap to even the load between different machines and to keep scanning for viruses even when a server goes down.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Output help information and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>-c FILE, --config-file=FILE</b></dt> 
<dd>Read configuration from FILE.</dd>
</dl> <h2>FILES</h2>
<p>/etc/clamav/clamav-milter.conf</p> <h2>AUTHOR</h2>
<p>aCaB &lt;acab@clamav.net&gt;</p> <h2>SEE ALSO</h2>
<p>sendmail(8), <a href="/docs/linux/man/5-clamav-milter-conf/">clamav-milter.conf</a>(5), <a href="/docs/linux/man/8-clamd/">clamd</a>(8), <a href="/docs/linux/man/5-clamd-conf/">clamd.conf</a>(5)</p>
