---
title: "gd_nframes64(3)"
name: "gd_nframes64"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_nframes64/"
description: "gd_nframes64 – report the size of a Dirfile, with largefile support"
---

<p>gd_nframes64 – report the size of a Dirfile, with largefile support</p>
 <h2>SYNOPSIS</h2>
<pre><code>#define GD_64BIT_API
#include &lt;getdata.h&gt;
gd_off64_t gd_nframes64(DIRFILE *dirfile);</code></pre><h2>DESCRIPTION</h2>
<p>This version of <b>gd_nframes</b>(3) uses a 64-bit offset type (<b>gd_off64_t</b>), where one is available, regardless of the size of <b>off_t</b>. It is only guaranteed to be available if <b>GD_64BIT_API</b> is defined before including getdata.h.</p>
<p>If <b>off_t</b> is a 64-bit type, this function will the same as <b>gd_nframes</b>(3). Otherwise, <b>gd_nframes</b>(3) will be a version of this function which uses a 32-bit <b>off_t</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_nframes</b>(3), <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)</p>
