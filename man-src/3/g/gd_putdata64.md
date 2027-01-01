---
title: "gd_putdata64(3)"
name: "gd_putdata64"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_putdata64/"
description: "gd_putdata64 – write data to a Dirfile database, with largefile support"
---

<p>gd_putdata64 – write data to a Dirfile database, with largefile support</p>
 <h2>SYNOPSIS</h2>
<pre><code>#define GD_64BIT_API
#include &lt;getdata.h&gt;
size_t gd_putdata64(DIRFILE *dirfile, const char *field_code, gd_off64_t first_frame, gd_off64_t first_sample, size_t num_frames, size_t num_samples, gd_type_t data_type, const void *data_out);</code></pre><h2>DESCRIPTION</h2>
<p>This version of <b>gd_putdata</b>(3) uses an explicitly 64-bit offset type (<b>gd_off64_t</b>), regardless of the size of <b>off_t</b>. It is only guaranteed to be available if <b>GD_64BIT_API</b> is defined before including getdata.h.</p>
<p>If <b>off_t</b> is a 64-bit type, this function will the same as <b>gd_putdata</b>(3). Otherwise, <b>gd_putdata</b>(3) will be a version of this function which uses a 32-bit <b>off_t</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_putdata</b>(3)</p>
