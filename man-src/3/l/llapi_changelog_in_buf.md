---
title: "llapi_changelog_in_buf(3)"
name: "llapi_changelog_in_buf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_changelog_in_buf/"
description: "llapi_changelog_in_buf – Check if there is changelog records in the internal buffer"
---

<p>llapi_changelog_in_buf – Check if there is changelog records in the internal buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_changelog_in_buf(void *priv);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_changelog_in_buf()</b> checks if there are still changelog records in the read buffer for the <i>priv</i> instance.</p>
<p><b>llapi_changelog_in_buf()</b> with <b>llapi_changelog_recv()</b> can be used to dequeue all the changelog records still in the read buffer.</p> <h2>RETURN VALUES</h2>
<p>Returns 1 if changelogs records are present in the internal read buffer, otherwise return 0.</p> <h2>AVAILABILITY</h2>
<p><b>llapi_changelog_in_buf</b> is part of the <b>lustre</b>(7) user application interface library since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_changelog_clear</b>(3), <b>llapi_changelog_get_fd</b>(3), <b>llapi_changelog_recv</b>(3), <b>llapi_changelog_start</b>(3), <b>llapi_changelog_start_user</b>(3), <b>lustreapi</b>(7)</p>
