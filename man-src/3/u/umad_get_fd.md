---
title: "umad_get_fd(3)"
name: "umad_get_fd"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_get_fd/"
description: "umad_get_fd – get the umad fd for the requested port"
---

<p>umad_get_fd – get the umad fd for the requested port</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_get_fd(int portid);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_get_fd()</b> returns the umad fd for the port specified by <i>portid.</i></p> <h2>RETURN VALUE</h2>
<p><b>umad_get_fd()</b> returns the fd for the <i>portid</i> requested or -EINVAL if <i>portid</i> is invalid.</p> <h2>AUTHOR</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 

</dl>
