---
title: "capng_have_capabilities(3)"
name: "capng_have_capabilities"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_have_capabilities/"
description: "capng_have_capabilities will check the selected internal capabilities sets to see what the status is."
---

<pre>capng_have_capabilities, capng_have_permitted_capabilities - check for capabilities</pre> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
capng_results_t capng_have_capabilities(capng_select_t set); capng_results_t capng_have_permitted_capabilities(void);</code></pre><h2>DESCRIPTION</h2>
<p>capng_have_capabilities will check the selected internal capabilities sets to see what the status is. The capabilities sets must be previously setup with calls to capng_get_caps_process, capng_get_caps_fd, or in some other way setup. The options are CAPNG_SELECT_CAPS for the traditional capabilities, CAPNG_SELECT_BOUNDS for the bounding set, CAPNG_SELECT_BOTH if checking both are desired, CAPNG_SELECT_AMBIENT if only checking the ambient capabilities, or CAPNG_SELECT_ALL if testing all sets is desired. When capabilities are checked, it will only look at the effective capabilities.</p>
<p>If, however, the source of capabilities comes from a file, then you may need to additionally check the permitted capabilities. It's for this reason that <b>capng_have_permitted_capabilities</b> was created. It takes no arguments because it simply checks the permitted set.</p>
 <h2>RETURN VALUE</h2>
<p>This function will return one of the following four self explanatory values: CAPNG_FAIL, CAPNG_NONE, CAPNG_PARTIAL, CAPNG_FULL.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_get_caps_process</b>(3), <b>capng_get_caps_fd</b>(3), <b>capng_have_capability</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
