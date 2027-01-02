---
title: "cl_hp_get_field(3)"
name: "cl_hp_get_field"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_hp_get_field/"
description: "cl_hp_get_field – Execute header parser"
---

<p>cl_hp_get_field – Execute header parser</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libcanlock-3/canlock-hp.h&gt;
char *cl_hp_get_field(const char *data, size_t data_len,
                      const char *field);</code></pre><h2>DESCRIPTION</h2>
<p>Note: Consider the function <b>cl_hp_unfold_field</b>() if the header field was already extracted by another header parser (but may still contain folding).</p>
<p>The <b>cl_hp_get_field</b>() function executes the header parser to extract and unfold a single header field. <br/> This implementation executes the <b>canlock-mhp</b> utility in a separate process.</p>
<p>The parameter <i>data</i> should point to the beginning of the input data. <br/> Specify the length of the input data with the <i>data_len</i> parameter. <br/> The name of a single header field must be specified with the <i>field</i> parameter.</p>
<p>The input data must be a message in canonical format (with US-ASCII encoded CRLF line breaks). If the message is in some local format (e.g. EBCDIC encoded or with LF line breaks), it must be converted to canonical format before it can be used as input.</p>
<p>The input data may be a naked header without message body, but the empty line separator after the header must always be present. The syntax of the extracted header field is not checked beyond the folding. The rest of the message need not be fully RFC 5536 conformant too, as long as all header fields start on new lines (and are correctly folded, so that there is no ambiguity). Common syntax errors (like 8-bit characters in the header) are ignored.</p> <h2>RETURN VALUE</h2>
<p>If the parser reports success, a pointer to the NUL-terminated output data is returned. Otherwise, <b>NULL</b> is returned.</p>
<p>On success, the caller is responsible to <b>free</b>() the memory block allocated for the output data.</p> <h2>AUTHORS</h2>
<p>Michael Baeuerle</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;mailto:michael.baeuerle@gmx.net&gt;.</p> <h2>STANDARDS</h2>
<p><b>cl_hp_get_field</b>() tries to comply with the following standards:</p>
<p>RFC 5322, RFC 5536</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b>cl_hp_parse_field</b>(3), <b>cl_hp_unfold_field</b>(3), <b>canlock-hfp</b>(1), <b>canlock-mhp</b>(1), <b>canlock</b>(1)</p>
