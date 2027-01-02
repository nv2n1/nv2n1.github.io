---
title: "kanshi(1)"
name: "kanshi"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kanshi/"
description: "kanshi – dynamic output configuration"
---

<p>kanshi – dynamic output configuration</p> <h2>SYNOPSIS</h2>
<pre><code>kanshi [options...]</code></pre><h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help message and quit.</p>
<p><b>-c, --config</b> &lt;config&gt;</p>
<p>Specifies a config file.</p>
<p><b>-l, --listen-fd</b> &lt;fd&gt;</p>
<p>Listen on the specified file descriptor for IPC.</p> <h2>DESCRIPTION</h2>
<p>kanshi is a Wayland daemon that automatically configures outputs.</p>
<p>kanshi is configured with a list of output profiles. Each profile contains a set of outputs. A profile will be automatically activated if all specified outputs are currently connected. A profile contains configuration for each output.</p>
<p>If kanshi receives a SIGHUP signal, it will reread its config file.</p> <h2>CONFIGURATION</h2>
<p>kanshi reads its configuration from <b>$XDG_CONFIG_HOME/kanshi/config</b>. If unset, <b>$XDG_CONFIG_HOME</b> defaults to <b>~/.config</b>.</p>
<p>An error is raised if no configuration file is found.</p>
<p>For information on the configuration file format, see <b>kanshi</b>(5).</p> <h2>AUTHORS</h2>
<p>Maintained by Simon Ser &lt;contact@emersion.fr&gt;, who is assisted by other open-source contributors. For more information about kanshi development, see &lt;https://gitlab.freedesktop.org/emersion/kanshi&gt;.</p> <h2>SEE ALSO</h2>
<p><b>kanshi</b>(5) <b>kanshictl</b>(1)</p>
