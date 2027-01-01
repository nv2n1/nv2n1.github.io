---
title: "nng_version(3)"
name: "nng_version"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_version/"
description: "nng_version – report library version"
---

<p>nng_version – report library version</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
const char * nng_version(void);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_version() function returns a human readable version number for <i>NNG</i>.</p>
<p>Additionally, compile time version information is available via some predefined macros:</p>
<p>NNG_MAJOR_VERSION</p>
<p>Major version number.</p>
<p>NNG_MINOR_VERSION</p>
<p>Minor version number.</p>
<p>NNG_PATCH_VERSION</p>
<p>Patch version number.</p>
<p><i>NNG</i> is developed and released using <i>Semantic Versioning 2.0</i> &lt;http://www.semver.org&gt;, and the version numbers reported refer to both the API and the library itself. (The ABI — application binary interface — between the library and the application is controlled in a similar, but different manner depending upon the link options and how the library is built.)</p> <h2>RETURN VALUES</h2>
<p>Null-terminated string containing the library version number.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng(7)</p>
