---
title: "xvqueryextension(3)"
name: "xvqueryextension"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvqueryextension/"
description: "XvQueryExtension – return version and release of extension"
---

<p>XvQueryExtension – return version and release of extension</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvQueryExtension(Display *dpy, unsigned int *p_version,
                    unsigned int *p_revision,
                    unsigned int *p_request_base,
                    unsigned int *p_event_base,
                    unsigned int *p_error_base);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>p_version</i></dt> 
<dd>Pointer to where the current version number of the <i>Xv</i> video extension is written.</dd> 
<dt><i>p_revision</i></dt> 
<dd>Pointer to where the revision number of the <i>Xv</i> video extension is written.</dd> 
<dt><i>p_request_base</i></dt> 
<dd>Pointer to where the extension major request number is returned</dd> 
<dt><i>p_event_base</i></dt> 
<dd>Pointer to where the extension event base is returned</dd> 
<dt><i>p_error_base</i></dt> 
<dd>Pointer to where the extension error base is returned</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvqueryextension/">XvQueryExtension</a></b>(3) returns the version and release numbers for the Xv video extension currently loaded on the system. The extension major request number, event base, and error base are also returned.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvqueryextension/">XvQueryExtension</a></b>(3) completed successfully.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv video extension is not available for the named display.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xv/">Xv</a></b>(3)</p>
