---
title: "reset(7)"
name: "reset"
section: "7"
letter: "r"
url: "/docs/linux/man/7-reset/"
description: "reset – restore the value of a run-time parameter to the default value"
---

<p>RESET – restore the value of a run-time parameter to the default value</p> <h2>SYNOPSIS</h2>
<pre><code>RESET configuration_parameter
RESET ALL</code></pre><h2>DESCRIPTION</h2>
<p><b>RESET</b> restores run-time parameters to their default values. <b>RESET</b> is an alternative spelling for</p>
 <pre>SET <i>configuration_parameter</i> TO DEFAULT</pre> <p>Refer to <b><a href="/docs/linux/man/7-set/">SET</a></b>(7) for details.</p>
<p>The default value is defined as the value that the parameter would have had, if no <b>SET</b> had ever been issued for it in the current session. The actual source of this value might be a compiled-in default, the configuration file, command-line options, or per-database or per-user default settings. This is subtly different from defining it as “the value that the parameter had at session start”, because if the value came from the configuration file, it will be reset to whatever is specified by the configuration file now. See Chapter 19 for details.</p>
<p>The transactional behavior of <b>RESET</b> is the same as <b>SET</b>: its effects will be undone by transaction rollback.</p> <h2>PARAMETERS</h2>
<p><i>configuration_parameter</i></p>
<p>Name of a settable run-time parameter. Available parameters are documented in Chapter 19 and on the <b><a href="/docs/linux/man/7-set/">SET</a></b>(7) reference page.</p>
<p>ALL</p>
<p>Resets all settable run-time parameters to default values.</p> <h2>EXAMPLES</h2>
<p>Set the <i>timezone</i> configuration variable to its default value:</p>
 <pre>RESET timezone;</pre> <h2>COMPATIBILITY</h2>
<p><b>RESET</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-set/">SET</a></b>(7), <b><a href="/docs/linux/man/7-show/">SHOW</a></b>(7)</p>
