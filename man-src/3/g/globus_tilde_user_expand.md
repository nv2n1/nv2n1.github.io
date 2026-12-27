---
title: "globus_tilde_user_expand(3)"
name: "globus_tilde_user_expand"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_tilde_user_expand/"
description: "globus_tilde_expand.h – Home Directory ~ expansion."
---

<p>globus_tilde_expand.h – Home Directory ~ expansion.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_types.h'</code></pre><h3>Macros</h3><pre><code>#define GLOBUS_TILDE_EXPAND
Expand ~. #define GLOBUS_TILDE_USER_EXPAND
Expand ~user.</code></pre><h3>Functions</h3><p>int globus_tilde_expand (unsigned long options, globus_bool_t url_form, char *inpath, char **outpath) Expand ~ and/or ~user in path strings.</p><h2>Detailed Description</h2>
<p>Home Directory ~ expansion.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
