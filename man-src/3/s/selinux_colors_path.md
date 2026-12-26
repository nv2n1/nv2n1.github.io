---
title: "selinux_colors_path(3)"
name: "selinux_colors_path"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_colors_path/"
description: "selinux_colors_path – Return a path to the active SELinux policy color configuration file"
---

<p>selinux_colors_path – Return a path to the active SELinux policy color configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
const char *selinux_colors_path(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_colors_path</b>() returns the path to the active policy color configuration file.</p>
<p>The path is built from the path returned by <b><a href="/docs/linux/man/3-selinux_policy_root/">selinux_policy_root</a></b>(3) with <i>/secolor.conf</i> appended.</p>
<p>This optional configuration file whose format is shown in <b><a href="/docs/linux/man/5-secolor-conf/">secolor.conf</a></b>(5), controls the colors to be associated with the <i>raw</i> context components of the <b><a href="/docs/linux/man/3-selinux_raw_context_to_color/">selinux_raw_context_to_color</a></b>(3) function when information is to be displayed by an SELinux color-aware application.</p> <h2>RETURN VALUE</h2>
<p>On success, the path to the active policy color configuration file is returned. If a path is not available NULL is returned.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-selinux_policy_root/">selinux_policy_root</a></b>(3), <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5), <b><a href="/docs/linux/man/3-selinux_raw_context_to_color/">selinux_raw_context_to_color</a></b>(3), <b><a href="/docs/linux/man/5-secolor-conf/">secolor.conf</a></b>(5)</p>
