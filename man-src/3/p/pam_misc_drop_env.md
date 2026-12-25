---
title: "pam_misc_drop_env(3)"
name: "pam_misc_drop_env"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_misc_drop_env/"
description: "pam_misc_drop_env – liberating a locally saved environment"
---

<p>pam_misc_drop_env – liberating a locally saved environment</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_misc.h&gt;
int
  pam_misc_drop_env(char **env);</code></pre><h2>DESCRIPTION</h2>
<p>This function is defined to complement the <b><a href="/docs/linux/man/3-pam_getenvlist/">pam_getenvlist</a></b>(3) function. It liberates the memory associated with <i>env</i>, <i>overwriting</i> with <i>0</i> all memory before <b>free()</b>ing it.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_getenvlist/">pam_getenvlist</a></b>(3), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p> <h2>STANDARDS</h2>
<p>The <b>pam_misc_drop_env</b> function is part of the <b>libpam_misc</b> Library and not defined in any standard.</p>
