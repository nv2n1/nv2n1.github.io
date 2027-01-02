---
title: "PX_open_gsf(3)"
name: "px_open_gsf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_open_gsf/"
description: "PX_open_gsf – read a Paradox file"
---

<p>PX_open_gsf – read a Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox-gsf.h&gt;
int PX_open_gsf(pxdoc_t *pxdoc, GsfInput *gsf)</code></pre><h2>DESCRIPTION</h2>
<p>Reads a Paradox file previously opened with the gsf library. pxdoc must be created before with PX_new(3) or PX_new2(3). This function is only available if pxlib has been configured with gsf support.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success and -1 on failure.</p> <h2>SEE ALSO</h2>
<p>PX_new2(3), PX_new(3), PX_open_file(3), PX_open_fp(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
