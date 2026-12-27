---
title: "lxc-update-config(1)"
name: "lxc-update-config"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-update-config/"
description: "lxc-update-config – update a legacy pre LXC 2.1 configuration file"
---

<p>lxc-update-config – update a legacy pre LXC 2.1 configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-update-config
{-c config}</code></pre><h2>DESCRIPTION</h2>
<p><b>lxc-update-config</b> detects any legacy configuration keys in the given <i>config</i> file and will replace them with the appropriate new configuration keys.</p>
<p><b>lxc-update-config</b> will first create a backup of the old <i>config</i> file in the same directory and name it <i>config.backup</i> and then update the original <i>config</i> file in place. In case the update fails to apply or leads to an invalid <i>config</i> file that cannot be used to start a container users can either compare <i>config</i> with <i>config.backup</i> and try to manually repair any the invalid configuration keys or simply rollback to the legacy configuration file by copying <i>config.backup</i> to <i>config</i>.</p>
<p>Any failures for <b>lxc-update-config</b> to generate a useable <i>config</i> file are a bug and should be reported upstream.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --config</b></dt> 
<dd>Path to the configuration file to update.</dd> 
<dt><b>-h, --help</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
