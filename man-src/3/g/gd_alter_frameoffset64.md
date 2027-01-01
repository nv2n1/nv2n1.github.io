---
title: "gd_alter_frameoffset64(3)"
name: "gd_alter_frameoffset64"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_alter_frameoffset64/"
description: "gd_frameoffset64, gd_alter_frameoffset64 – report or change the frame offset of fields in a dirfile, with largefile support"
---

<p>gd_frameoffset64, gd_alter_frameoffset64 – report or change the frame offset of fields in a dirfile, with largefile support</p>
 <h2>SYNOPSIS</h2>
<pre><code>#define GD_64BIT_API
#include &lt;getdata.h&gt;
gd_off64_t gd_frameoffset(DIRFILE *dirfile, int fragment_index);
int gd_alter_frameoffset64(DIRFILE *dirfile, gd_off64_t offset, int fragment_index, int move);</code></pre><h2>DESCRIPTION</h2>
<p>These versions of <b>gd_frameoffset</b>(3) and <b>gd_alter_frameoffset</b>(3) use a 64-bit offset type (<b>gd_off64_t</b>), where one is available, regardless of the size of <b>off_t</b>. They are only available if <b>GD_64BIT_API</b> has been defined before including getdata.h.</p>
<p>If <b>off_t</b> is a 64-bit type, these functions will the same as <b>gd_framenum_subset</b>(3) and <b>gd_alter_frameoffset</b>(3). Otherwise, <b>gd_framenum_subset</b>(3) and <b>gd_alter_frameoffset</b>(3) will be versions of these function which use a 32-bit <b>off_t</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alter_frameoffset</b>(3), <b>gd_frameoffset</b>(3), <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)</p>
