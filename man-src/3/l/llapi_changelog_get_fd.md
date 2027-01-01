---
title: "llapi_changelog_get_fd(3)"
name: "llapi_changelog_get_fd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_changelog_get_fd/"
description: "llapi_changelog_get_fd – Return the file descriptor of the changelog device"
---

<p>llapi_changelog_get_fd – Return the file descriptor of the changelog device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_changelog_get_fd(void *priv);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_changelog_get_fd()</b> returns the file descriptor of changelog char device for the instance <i>priv</i>.</p>
<p>This can be used to call <b>poll()</b> on the file descriptor to get events on the changelog device.</p> <h2>RETURN VALUES</h2>
<p>Return the file descriptor on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><small>-EINVAL</small></dt> 
<dd><i>priv</i> argument is invalid.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_changelog_get_fd</b> is part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b>llapi_changelog_clear</b>(3), <b>llapi_changelog_in_buf</b>(3), <b>llapi_changelog_recv</b>(3), <b>llapi_changelog_start</b>(3), <b>llapi_changelog_start_user</b>(3), <b>lustreapi</b>(7)</p>
