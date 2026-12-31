---
title: "kfd(8)"
name: "kfd"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kfd/"
description: "kfd – receive forwarded tickets"
---

<p><code>kfd</code> – receive forwarded tickets</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kfd</code></td> <td>[<code>-p</code> <var>port</var> | <code>--port</code>=<var>port</var>] [<code>-i</code> | <code>--inetd</code>] [<code>-R</code> <var>regpag</var> | <code>--regpag</code>=<var>regpag</var>] [<code>-h</code> | <code>--help</code>] [<code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This is the daemon for <a href="/docs/linux/man/1-kf/">kf</a>(1). Supported options:</p>
<dl> 
<dt><code>-p</code> <var>port</var>, <code>--port</code>=<var>port</var></dt> 
<dd>port to listen to</dd> 
<dt><code>-i</code>, <code>--inetd</code></dt> 
<dd>not started from inetd</dd> 
<dt><code>-R</code> <var>regpag</var>, <code>--regpag=</code><var>regpag</var></dt> 
<dd>path to regpag binary</dd>
</dl> <h2>EXAMPLES</h2>
<p>Put the following in /etc/inetd.conf:</p> <pre>kf	stream	tcp	nowait	root	/usr/heimdal/libexec/kfd	kfd</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-kf/">kf</a>(1)</p>
