---
title: "capng_update(3)"
name: "capng_update"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_update/"
description: "capng_update – update the stored capabilities settings"
---

<p>capng_update – update the stored capabilities settings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
int capng_update(capng_act_t action, capng_type_t type,unsigned int capability);</code></pre><h2>DESCRIPTION</h2>
<p>capng_update will update the internal POSIX capabilities settings based on the options passed to it. The action should be either CAPNG_DROP to set the capability bit to 0, or CAPNG_ADD to set the capability bit to 1. The operation is performed on the capability set specified in the type parameter. The values are: CAPNG_EFFECTIVE, CAPNG_PERMITTED, CAPNG_INHERITABLE, CAPNG_BOUNDING_SET, or CAPNG_AMBIENT. The values may be or'ed together to perform the same operation on multiple sets. The last parameter, capability, is the capability define as given in linux/capability.h.</p>
 <h2>RETURN VALUE</h2>
<p>This returns 0 on success and -1 on failure.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_updatev</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
