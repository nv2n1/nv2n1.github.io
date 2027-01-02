---
title: "cl_hp_unfold_field(3)"
name: "cl_hp_unfold_field"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_hp_unfold_field/"
description: "cl_hp_unfold_field – Unfold header field"
---

<p>cl_hp_unfold_field – Unfold header field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libcanlock-3/canlock-hp.h&gt;
char *cl_hp_unfold_field(const char *data, size_t *data_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cl_hp_unfold_field</b>() function unfolds a header field.</p>
<p>The parameter <i>data</i> should point to the beginning of the input data. <br/> Specify the length of the input data with the value pointed to by the <i>data_len</i> parameter.</p>
<p>RFC 5322 specifies in Section 2.2 that CR and LF control characters in header field bodies are allowed for folding use only. This function removes all CR and LF control characters from the input data.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion a pointer to a new memory block, containing the unfolded header field with NUL-termination, is returned. Otherwise, <b>NULL</b> is returned.</p>
<p>On success, the caller is responsible to <b>free</b>() the memory block allocated for the output data.</p>
<p>On success the value pointed to by <i>data_len</i> is updated to the length of the unfolded header field (without NUL-termination).</p> <h2>AUTHORS</h2>
<p>Michael Baeuerle</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mailto:michael.baeuerle@gmx.net&gt;.</p> <h2>STANDARDS</h2>
<p><b>cl_hp_unfold_field</b>() tries to comply with the following standards:</p>
<p>RFC 5322</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b>cl_hp_get_field</b>(3), <b>cl_hp_parse_field</b>(3), <b>canlock-hfp</b>(1), <b>canlock-mhp</b>(1), <b>canlock</b>(1)</p>
