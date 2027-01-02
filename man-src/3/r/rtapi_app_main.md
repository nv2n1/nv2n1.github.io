---
title: "rtapi_app_main(3)"
name: "rtapi_app_main"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_app_main/"
description: "rtapi_app_main – User-provided function to initialize a component"
---

<p>rtapi_app_main – User-provided function to initialize a component</p>
 <h2>SYNTAX</h2>
<pre><b>#include &lt;rtapi_app.h&gt;</b></pre>
<pre><b>int rtapi_app_main(void) {</b><i>...</i><b>}</b></pre> <h2>ARGUMENTS</h2>
<p>None</p>
 <h2>DESCRIPTION</h2>
<p>The body of <b>rtapi_app_main</b>, which is provided by the component author, generally consists of a call to rtapi_init or hal_init, followed by other component-specific initialization code.</p>
 <h2>RETURN VALUE</h2>
<p>Return 0 for success. Return a negative errno value (e.g., -EINVAL) on error. Existing code also returns RTAPI or HAL error values, but using negative errno values gives better diagnostics from insmod.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Called automatically by the rtapi infrastructure in an initialization (not realtime) context.</p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_app_exit(3rtapi)</b>, <b>rtapi_init(3rtapi)</b>, <b>hal_init(3hal)</b></p>
