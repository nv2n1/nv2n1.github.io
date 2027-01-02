---
title: "unixserver(1)"
name: "unixserver"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unixserver/"
description: "unixserver – UNIX domain socket server"
---

<p>unixserver – UNIX domain socket server</p>
 <h2>SYNOPSIS</h2>
<pre><code>unixserver [options] socket program</code></pre><h2>DESCRIPTION</h2>
<p>Unixserver is UNIX domain socket server that conform to UCSPI, the UNIX Client-Server Program Interface.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-q </b></dt> 
<dd>Quiet. Do not print any messages.</dd> 
<dt><b>-Q </b></dt> 
<dd>(default) Print error messages.</dd> 
<dt><b>-v </b></dt> 
<dd>Verbose. Print error and status messages.</dd> 
<dt><b>-d </b></dt> 
<dd>Do not delete the socket file on exit.</dd> 
<dt><b>-D </b></dt> 
<dd>(default) Delete the socket file on exit.</dd> 
<dt><b>-u UID </b></dt> 
<dd>Change user id to UID after creating socket.</dd> 
<dt><b>-g GID </b></dt> 
<dd>Change group id to GID after creating socket.</dd> 
<dt><b>-U </b></dt> 
<dd>Same as '-u $UID -g $GID'.</dd> 
<dt><b>-o UID</b></dt> 
<dd>Make the socket owned by UID.</dd> 
<dt><b>-r GID</b></dt> 
<dd>Make the socket group owned by GID.</dd> 
<dt><b>-O</b></dt> 
<dd>Same as '-o $SOCKET_UID -r $SOCKET_GID'.</dd> 
<dt><b>-p PERM</b></dt> 
<dd>Set the permissions on the created socket (in octal). Note: this option, if set, overrides the mask below. (defaults to 0666 minus umask)</dd> 
<dt><b>-m MASK </b></dt> 
<dd>Set umask to MASK (in octal) before creating socket. (defaults to 0, previous value is restored afterwards)</dd> 
<dt><b>-c N </b></dt> 
<dd>Do not handle more than N simultaneous connections. (default 10)</dd> 
<dt><b>-b N </b></dt> 
<dd>Allow a backlog of N connections.</dd> 
<dt><b>-B BANNER </b></dt> 
<dd>Write BANNER to the client immediately after connecting.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>unixclient(1), unixcat(1) http://cr.yp.to/proto/ucspi.txt</p>
 <h2>AUTHOR</h2>
<p>ucspi-unix package was written by Bruce Guenter &lt;bruceg@em.ca&gt;</p>

<p>This manual page was originally written by Tomas Kuliavas &lt;tokul@bigfoot.com&gt; for the Debian GNU/Linux system, but may be used elsewhere under the GPL.</p>
