---
title: "unixclient(1)"
name: "unixclient"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unixclient/"
description: "unixclient – UNIX domain socket client"
---

<p>unixclient – UNIX domain socket client</p>
 <h2>SYNOPSIS</h2>
<pre><code>unixclient [options] socket program</code></pre><h2>DESCRIPTION</h2>
<p>Unixclient is UNIX domain socket client that conform to UCSPI, the UNIX Client-Server Program Interface.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-q </b></dt> 
<dd>Quiet. Do not print any messages.</dd> 
<dt><b>-Q </b></dt> 
<dd>(default) Print error messages.</dd> 
<dt><b>-v </b></dt> 
<dd>Verbose. Print error and status messages. <b>-c N </b> Do not handle more than N simultaneous connections. (default 10)  </dd>
</dl> <h2>SEE ALSO</h2>
<p>unixserver(1), unixcat(1) http://cr.yp.to/proto/ucspi.txt</p>
 <h2>AUTHOR</h2>
<p>ucspi-unix package was written by Bruce Guenter &lt;bruceg@em.ca&gt;</p>

<p>This manual page was originally written by Tomas Kuliavas &lt;tokul@bigfoot.com&gt; for the Debian GNU/Linux system, but may be used elsewhere under the GPL.</p>
