---
title: "nvmf_hostnqn_from_file(2)"
name: "nvmf_hostnqn_from_file"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_hostnqn_from_file/"
description: "nvmf_hostnqn_from_file – Reads the host nvm qualified name from the config default location"
---

<p>nvmf_hostnqn_from_file – Reads the host nvm qualified name from the config default location</p> <h2>SYNOPSIS</h2>
<pre><code>char * nvmf_hostnqn_from_file</code></pre> <h2>DESCRIPTION</h2>
<p>Retrieve the qualified name from the config file located in $SYSCONFIDR/nvme. $SYSCONFDIR is usually /etc.</p> <h2>RETURN</h2>
<p>The host nqn, or NULL if unsuccessful. If found, the caller is responsible to free the string.</p>
