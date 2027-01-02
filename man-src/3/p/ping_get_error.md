---
title: "ping_get_error(3)"
name: "ping_get_error"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ping_get_error/"
description: "ping_get_error – Return the last error message"
---

<p>ping_get_error – Return the last error message</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;oping.h&gt;
  const char *ping_get_error (pingobj_t *obj);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ping_get_error</b> method returns an error message indicating the last error encountered. <b>This method is not thread safe whatsoever.</b></p> <h2>RETURN VALUE</h2>
<p>A &quot;const&quot; string representing the last error or an empty string if no error was encountered yet.</p> <h2>SEE ALSO</h2>
<p><b>liboping</b>(3)</p> <h2>AUTHOR</h2>
<p>liboping is written by Florian &quot;octo&quot; Forster &lt;ff at octo.it&gt;. Its homepage can be found at &lt;http://noping.cc/&gt;.</p>
<p>Copyright (c) 2006-2017 by Florian &quot;octo&quot; Forster.</p>
