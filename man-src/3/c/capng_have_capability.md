---
title: "capng_have_capability(3)"
name: "capng_have_capability"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_have_capability/"
description: "capng_have_capability – check for specific capability"
---

<p>capng_have_capability – check for specific capability</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
int capng_have_capability(capng_type_t which, unsigned int capability);</code></pre><h2>DESCRIPTION</h2>
<p>capng_have_capability will check the specified internal capabilities set to see if the specified capability is set. The capabilities sets must be previously setup with calls to capng_get_caps_process, capng_get_caps_fd, or in some other way setup. The values for which should be one of: CAPNG_EFFECTIVE, CAPNG_PERMITTED, CAPNG_INHERITABLE, CAPNG_BOUNDING_SET, or CAPNG_AMBIENT.</p>
 <h2>RETURN VALUE</h2>
<p>This function will return 1 if yes and 0 otherwise.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_get_caps_process</b>(3), <b>capng_get_caps_fd</b>(3), <b>capng_have_capabilities</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
