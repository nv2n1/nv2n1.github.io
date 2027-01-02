---
title: "unibi_terminfo_dirs(3)"
name: "unibi_terminfo_dirs"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_terminfo_dirs/"
description: "unibi_terminfo_dirs – fallback terminfo search path"
---

<p>unibi_terminfo_dirs – fallback terminfo search path</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 extern const char *const unibi_terminfo_dirs;</code></pre><h2>DESCRIPTION</h2>
<p>A colon-separated list of directories that is used by &quot;unibi_from_term&quot; if &quot;TERMINFO_DIRS&quot; is not set.</p> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_from_term</b>(3)</p>
