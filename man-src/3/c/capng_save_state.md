---
title: "capng_save_state(3)"
name: "capng_save_state"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_save_state/"
description: "capng_save_state – get the internal library state"
---

<p>capng_save_state – get the internal library state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
void *capng_save_state(void);</code></pre><h2>DESCRIPTION</h2>
<p>capng_save_state is a function that returns a pointer to the internal state of the libcap-ng library. It should be considered opaque and not for alteration directly. This function should be used when you suspect a third party library may use libcap-ng also and want to make sure it doesn't alter something important. This function is not available in the python bindings.</p>
 <h2>RETURN VALUE</h2>
<p>This returns NULL on failure and a non-NULL pointer otherwise.</p>
 <h2>NOTES</h2>
<p>The structure returned by capng_save_state is malloc'd; it should be free'd if not used.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_restore_state</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
