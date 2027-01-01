---
title: "gd_framenum_subset64(3)"
name: "gd_framenum_subset64"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_framenum_subset64/"
description: "gd_framenum_subset64 – perform a reverse look-up on a monotonic Dirfile field, with largefile support."
---

<p>gd_framenum_subset64 – perform a reverse look-up on a monotonic Dirfile field, with largefile support.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#define GD_64BIT_API
#include &lt;getdata.h&gt;
double gd_framenum_subset64(DIRFILE *dirfile, const char *field_code, double value, gd_off64_t field_start, gd_off64_t field_end);</code></pre><h2>DESCRIPTION</h2>
<p>This version of <b>gd_framenum_subset</b>(3) uses a 64-bit offset type (<b>gd_off64_t</b>), where one is available, regardless of the size of <b>off_t</b>. It is only guaranteed to be available if <b>GD_64BIT_API</b> is defined before including getdata.h.</p>
<p>If <b>off_t</b> is a 64-bit type, this function will the same as <b>gd_framenum_subset</b>(3). Otherwise, <b>gd_framenum_subset</b>(3) will be a version of this function which uses a 32-bit <b>off_t</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_framenum_subset</b>(3), <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)</p>
