---
title: "nvmf_hostid_from_file(2)"
name: "nvmf_hostid_from_file"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_hostid_from_file/"
description: "nvmf_hostid_from_file – Reads the host identifier from the config default location"
---

<p>nvmf_hostid_from_file – Reads the host identifier from the config default location</p> <h2>SYNOPSIS</h2>
<pre><code>char * nvmf_hostid_from_file</code></pre> <h2>DESCRIPTION</h2>
<p>Retrieve the host idenditifer from the config file located in $SYSCONFDIR/nvme/. $SYSCONFDIR is usually /etc.</p> <h2>RETURN</h2>
<p>The host identifier, or NULL if unsuccessful. If found, the caller is responsible to free the string.</p>
