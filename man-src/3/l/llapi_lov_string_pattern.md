---
title: "llapi_lov_string_pattern(3)"
name: "llapi_lov_string_pattern"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_lov_string_pattern/"
description: "llapi_lov_pattern_string – convert LOV_PATTERN mask to string"
---

<p>llapi_lov_pattern_string – convert LOV_PATTERN mask to string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_lov_pattern_string(enum lov_pattern pattern, char *buf, size_t buflen);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_lov_pattern_string()</b> converts the <i>pattern</i> mask to a comma-separated string of pattern names in the <i>buf</i> buffer, up to <i>buflen</i> bytes in length.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_lov_pattern_string()</b> returns a pointer to the <b>buf</b> string on success, or NULL on failure (currently only in case of buffer overflow).</p> <h2>AVAILABILITY</h2>
<p><b>llapi_lov_pattern_string</b>() is part of the <b>lustre</b>(7) user application interface library since release 2.17.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_lov_string_pattern</b>(3), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
