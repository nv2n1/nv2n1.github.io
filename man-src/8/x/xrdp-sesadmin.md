---
title: "xrdp-sesadmin(8)"
name: "xrdp-sesadmin"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xrdp-sesadmin/"
description: "xrdp-sesadmin – console XRDP sessions administration tool"
---

<p>xrdp-sesadmin – console XRDP sessions administration tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>xrdp-sesadmin [options] -c=command</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>xrdp-sesadmin</b> command.</p>
<p><b>xrdp-sesadmin</b> is a console program to administer running XRDP sessions.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-u=</b><i>username</i></dt> 
<dd>Retained for compatibility, but ignored.  </dd> 
<dt><b>-p=</b><i>password</i></dt> 
<dd>Retained for compatibility, but ignored.  </dd> 
<dt><b>-i=</b><i>port</i></dt> 
<dd>The sesman <i>UNIX domain socket</i> to connect to. Defaults to <b>sesman.socket</b>. If no path is specified for the socket, a default of /run/xrdp/sockdir is used.  </dd> 
<dt><b>-c=</b><i>command</i></dt> 
<dd>Specifies the <i>command</i> to execute on the server. Valid commands are:</dd>
</dl> <dl> 
<dt><b>list</b></dt> 
<dd>List active sessions for the current user.</dd> 
<dt><b>kill:</b><i>sid</i></dt> 
<dd>Kills the session specified the given <i>session id</i>. (not yet implemented).</dd>
</dl>  <h2>FILES</h2>
<p>xrdp-sesadmin.log</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-xrdp/">xrdp</a></b>(8).</p>
<p>More info on <b>xrdp</b> can be found on the <a href="http://www.xrdp.org/">xrdp homepage</a></p>
