---
title: "sg_internal-intro(3)"
name: "sg_internal-intro"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_internal-intro/"
description: "sg_internal-intro – get system statistics"
---

<p>sg_internal-intro – get system statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include "tools.h"</code></pre><h2>DESCRIPTION</h2>
<p>The statgrab library is organised into components, whereby each component contains interrelated functions. Other components are made known to the globals component by filling a sg_comp_init structure and appending it to the list comp_info in <i>src/libstatgrab/globals.c</i>. See <b>sg_comp_init</b>(3) for details.</p>
<p>The error managing component is a mixed one, partially public (getting error status), partially private (modifying error status). The last error is held per thread once error component initialisation is run once.</p>
<p>The memory management is done by the vector and tools components. The memory management covers optimised vector management (creating, resizing, freeing, comparing, ...) and dynamic storage management (improved string management).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libstatgrab/">libstatgrab</a></b>(3) <b>sg_intro</b>(3) <b>sg_set_error</b>(3) <b>sg_comp_init</b>(3) <b>sg_vector_create</b>(3) <b>sg_update_string</b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
