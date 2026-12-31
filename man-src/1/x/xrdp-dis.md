---

title: "xrdp-dis(1)"
name: "xrdp-dis"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xrdp-dis/"
description: "xrdp-dis – xrdp disconnect utility"
---

<p>xrdp-dis – xrdp disconnect utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>xrdp-dis</code></pre><h2>DESCRIPTION</h2>
<p><b>xrdp-dis</b> is run with no parameters to disconnect your xrdp session.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/run/xrdp/sockdir/xrdp_disconnect_display_*</i></dt> 
<dd>UNIX socket used to communicate the disconnect request to xorgxrdp.  </dd>
</dl> <h2>KNOWN ISSUES</h2>
<dl> 
<dt>This utility doesn't support disconnecting Xvnc sessions so far.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-xrdp/">xrdp</a></b>(8).</p>
