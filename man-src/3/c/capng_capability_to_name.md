---
title: "capng_capability_to_name(3)"
name: "capng_capability_to_name"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_capability_to_name/"
description: "capng_capability_to_name – convert capability integer to text"
---

<p>capng_capability_to_name – convert capability integer to text</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
const char *capng_capability_to_name(unsigned int capability);</code></pre><h2>DESCRIPTION</h2>
<p>capng_capability_to_name will take the integer being passed and look it up to see what its text string representation would be. The integer being input must be in the valid range defined in linux/capability.h. The string that is output is the same as the define text from linux/capability.h with the CAP_ prefix removed and lower case. This is useful for taking integer representation and converting it to something more user friendly for display.</p>
 <h2>RETURN VALUE</h2>
<p>This returns a NULL pointer on failure and the correct string otherwise.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_name_to_capability</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
