---
title: "llapi_lov_pattern_string(3)"
name: "llapi_lov_pattern_string"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_lov_pattern_string/"
description: "llapi_lov_string_pattern – convert pattern name string to LOV_PATTERN mask"
---

<p>llapi_lov_string_pattern – convert pattern name string to LOV_PATTERN mask</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_lov_string_pattern(const char *string, enum lov_pattern *pattern);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_lov_string_pattern()</b> converts the comma-separated list of LOV pattern names in <i>string</i> to a mask of <b>LOV_PATTERN_*</b> flags returned in <i>pattern</i>.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_lov_string_pattern(</b>) returns 0 on success, or <b>-EINVAL</b> on failure (in which case, errno is set appropriately).</p> <h2>AVAILABILITY</h2>
<p><b>llapi_lov_string_pattern</b>() is part of the <b>lustre</b>(7) user application interface library since release 2.17.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_lov_pattern_string</b>(3), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
