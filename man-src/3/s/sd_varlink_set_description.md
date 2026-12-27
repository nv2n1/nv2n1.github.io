---
title: "sd_varlink_set_description(3)"
name: "sd_varlink_set_description"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_varlink_set_description/"
description: "sd_varlink_set_description, sd_varlink_get_description – Set or query description of a Varlink connection object"
---

<p>sd_varlink_set_description, sd_varlink_get_description – Set or query description of a Varlink connection object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-varlink.h&gt;
int sd_varlink_set_description(sd_varlink *link, const char *description);
const char* sd_varlink_get_description(sd_varlink *link);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_varlink_set_description()</b> sets the description string that is used in logging to the specified string. The string is copied internally and freed when the Varlink connection object is deallocated. The <i>description</i> argument may be <b>NULL</b>, in which case the description is unset.</p>
<p><b>sd_varlink_get_description()</b> returns a description string for the specified Varlink connection. This string may have been previously set with <b>sd_varlink_set_description()</b>. If not set this way, a default string or <b>NULL</b> may be returned, depending how the connection was allocated and set up.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_varlink_set_description()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code. <b>sd_varlink_get_description()</b> returns either <b>NULL</b> or a pointer to the description string.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An argument is invalid.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_varlink_set_description()</b> was added in version 257.</p>
<p><b>sd_varlink_get_description()</b> was added in version 258.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-varlink</b>(3)</p>
