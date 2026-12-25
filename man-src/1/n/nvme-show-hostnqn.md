---
title: "nvme-show-hostnqn(1)"
name: "nvme-show-hostnqn"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-show-hostnqn/"
description: "nvme-show-hostnqn – Show the host NQN configured for the system"
---

<p>nvme-show-hostnqn – Show the host NQN configured for the system</p> <h2>SYNOPSIS</h2>
<pre><code>nvme show-hostnqn [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Show the host NQN configured for the system. If /etc/nvme/hostnqn is not present and systemd application-specific machine IDs are available, this will show the systemd-generated host NQN for the system.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>nvme show-hostnqn</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
