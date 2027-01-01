---
title: "gd_tell64(3)"
name: "gd_tell64"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_tell64/"
description: "gd_tell64 – retrieve data from a Dirfile database, with largefile support"
---

<p>gd_tell64 – retrieve data from a Dirfile database, with largefile support</p>
 <h2>SYNOPSIS</h2>
<pre><code>#define GD_64BIT_API
#include &lt;getdata.h&gt;
gd_off64_t gd_tell64(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>This version of <b>gd_tell</b>(3) uses an exmplicitly 64-bit offset type (<b>gd_off64_t</b>), regardless of the size of <b>off_t</b>. It is only guaranteed to be available if <b>GD_64BIT_API</b> is defined before including getdata.h.</p>
<p>If <b>off_t</b> is a 64-bit type, this function will the same as <b>gd_tell</b>(3). Otherwise, <b>gd_tell</b>(3) will be a version of this function which uses a 32-bit <b>off_t</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_tell</b>(3)</p>
