---
title: "log4c_layout_type_dated_local_r.h(3)"
name: "log4c_layout_type_dated_local_r-h"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_layout_type_dated_local_r-h/"
description: "layout_type_dated_local_r.h – Implement a dated layout (reentrant) with local time."
---

<p>layout_type_dated_local_r.h – Implement a dated layout (reentrant) with local time.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;
#include &lt;log4c/layout.h&gt;</code></pre><h2>Detailed Description</h2>
<p>Implement a dated layout (reentrant) with local time.</p>
<p>In log4j.PatternLayout conventions, the dated_local_r layout has the following conversion pattern: &quot;%d %P %c - %m\n&quot;.</p>

<p>Where</p>
<ul> <li>&quot;%d&quot; is the date of the logging event</li> <li>&quot;%P&quot; is the priority of the logging event</li> <li>&quot;%c&quot; is the category of the logging event</li> <li>&quot;%m&quot; is the application supplied message associated with the logging event</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
