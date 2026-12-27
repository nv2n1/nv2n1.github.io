---
title: "capng_restore_state(3)"
name: "capng_restore_state"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_restore_state/"
description: "capng_restore_state – set the internal library state"
---

<p>capng_restore_state – set the internal library state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
void capng_restore_state(void **state);</code></pre><h2>DESCRIPTION</h2>
<p>capng_restore_state is a function that takes the state information previously saved by capng_save_state and restores the libraries internal state. This function is not available in the python bindings.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>NOTES</h2>
<p>capng_restore_state free's the previously malloc'd state, thus the state can't be restored multiple times.</p>
<p>The working pid is part of the restored state, if restoring the state to a different thread, capng_setpid can be used to update it.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_save_state</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
