---
title: "cl_hp_parse_field(3)"
name: "cl_hp_parse_field"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_hp_parse_field/"
description: "cl_hp_parse_field – Execute field parser"
---

<p>cl_hp_parse_field – Execute field parser</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libcanlock-3/canlock-hp.h&gt;
char *cl_hp_parse_field(const char *data, size_t data_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cl_hp_parse_field</b>() function executes the header field parser. <br/> This implementation executes the <b>canlock-hfp</b> utility in a separate process.</p>
<p>The parameter <i>data</i> should point to the beginning of the input data. <br/> Specify the length of the input data with the <i>data_len</i> parameter.</p>
<p>The input data must be an unfolded &quot;Cancel-Lock&quot; or &quot;Cancel-Key&quot; header field without line break at the end. <br/> The function <b>cl_hp_get_field</b>() can be used to extract a field from the message header. <br/> The function <b>cl_hp_unfold_field</b>() can be used to remove potential folding from an already extracted header field.</p> <h2>RETURN VALUE</h2>
<p>If the parser reports success, a pointer to the NUL-terminated output data is returned. Otherwise, <b>NULL</b> is returned.</p>
<p>On success, the caller is responsible to <b>free</b>() the memory block allocated for the output data.</p> <h2>AUTHORS</h2>
<p>Michael Baeuerle</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mailto:michael.baeuerle@gmx.net&gt;.</p> <h2>STANDARDS</h2>
<p><b>cl_hp_parse_field</b>() tries to comply with the following standards:</p>
<p>RFC 8315</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b>cl_hp_get_field</b>(3), <b>cl_hp_unfold_field</b>(3), <b>canlock-hfp</b>(1), <b>canlock-mhp</b>(1), <b>canlock</b>(1)</p>
