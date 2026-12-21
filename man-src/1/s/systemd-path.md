---

title: "systemd-path(1)"
name: "systemd-path"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-path/"
description: "systemd-path – List and query system and user paths"
---

<p>systemd-path – List and query system and user paths</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-path [OPTIONS...] [NAME...]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-path</b> may be used to query system and user paths. The tool makes many of the paths described in <b><a href="/docs/linux/man/7-file-hierarchy/">file-hierarchy</a></b>(7) available for querying.</p>
<p>When invoked without arguments, a list of known paths and their current values is shown. When at least one argument is passed, the path with this name is queried and its value shown. The variables whose name begins with &quot;search-&quot; do not refer to individual paths, but instead to a list of colon-separated search paths, in their order of precedence.</p>
<p>Note that paths which depend on environment variables are computed with <b>systemd-path</b>'s invoked environment, and not the system or user manager's environment. As such, the output of <b>systemd-path</b> may not reflect the behavior of manager processes.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--suffix=</b></p>
<p>Printed paths are suffixed by the specified string.</p><p>Added in version 215.</p> <p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/7-file-hierarchy/">file-hierarchy</a></b>(7)</p>
