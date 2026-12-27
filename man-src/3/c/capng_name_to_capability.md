---
title: "capng_name_to_capability(3)"
name: "capng_name_to_capability"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_name_to_capability/"
description: "capng_name_to_capability – convert capability text to integer"
---

<p>capng_name_to_capability – convert capability text to integer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
int capng_name_to_capability(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>capng_name_to_capability will take the string being passed and look it up to see what its integer value would be. The string being input is the same name as the define in linux/capability.h with the CAP_ prefix removed. The string case does not matter. The integer that is output is the same as the define would be from linux/capability.h. This is useful for taking string input and converting to something that can be used with capng_update.</p>
 <h2>RETURN VALUE</h2>
<p>This returns a negative number on failure and the correct define otherwise.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_capability_to_name</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
