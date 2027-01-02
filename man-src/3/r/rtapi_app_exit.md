---
title: "rtapi_app_exit(3)"
name: "rtapi_app_exit"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_app_exit/"
description: "rtapi_app_exit – User-provided function to shut down a component"
---

<p>rtapi_app_exit – User-provided function to shut down a component</p>
 <h2>SYNTAX</h2>
<pre><b>#include &lt;rtapi_app.h&gt;</b></pre>
<pre><b>void rtapi_app_exit(void) {</b><i>...</i><b>}</b></pre> <h2>ARGUMENTS</h2>
<p>None</p>
 <h2>DESCRIPTION</h2>
<p>The body of <b>rtapi_app_exit</b>, which is provided by the component author, generally consists of a call to rtapi_exit or hal_exit, preceded by other component-specific shutdown code.</p>
<p>This code is called when unloading a component which successfully initialized (i.e., returned zero from its <b>rtapi_app_main</b>). It is not called when the component did not successfully initialize.</p>
 <h2>RETURN CODE</h2>
<p>None.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Called automatically by the rtapi infrastructure in an initialization (not realtime) context.</p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_app_main(3rtapi)</b>, <b>rtapi_exit(3rtapi)</b>, <b>hal_exit(3hal)</b></p>
