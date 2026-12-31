---
title: "make_version(3)"
name: "make_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-make_version/"
description: "MAKE_VERSION – Create a 32 bit integer from the Allegro version"
---

<p>MAKE_VERSION – Create a 32 bit integer from the Allegro version</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
Macro MAKE_VERSION(a, b, c)</code></pre><h2>DESCRIPTION</h2>
<p>This macro can be used to check if some Allegro version is (binary) compatible with the current version. It is safe to use &gt; and &lt; to check if one version is more recent than another. The third number is ignored if the second number is even, so MAKE_VERSION(4, 2, 0) is equivalent to MAKE_VERSION(4, 2, 1). This is because of our version numbering policy since 4.0.0: the second number is even for stable releases, which must be ABI-compatible with earlier versions of the same series. This macro is mainly useful for addon packages and libraries. See the `ABI compatibility information' section of the manual for more detailed information. Example:</p>

<pre>   /* Check if the current version is compatible with Allegro 4.2.0 */
   #if (MAKE_VERSION(4, 2, 0) &lt;= MAKE_VERSION(ALLEGRO_VERSION, \
                      ALLEGRO_SUB_VERSION, ALLEGRO_WIP_VERSION))
      /* Allegro 4.2.0 compatibility */
   #else
      /* Work-around */
   #endif</pre>
 <h2>SEE ALSO</h2>
<p><b>ALLEGRO_VERSION</b>(3alleg4), <b>ALLEGRO_SUB_VERSION</b>(3alleg4), <b>ALLEGRO_WIP_VERSION</b>(3alleg4)</p>
