---
title: "distrobox-list(1)"
name: "distrobox-list"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distrobox-list/"
description: "distrobox-list lists available distroboxes."
---

<dl> 
 
<dd> <pre>distrobox list
distrobox-list
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-list lists available distroboxes. It detects them and lists them separately from the rest of normal containers.</p> <h2>SYNOPSIS</h2>
<p>distrobox list</p><dl> 
 
<dd> <pre>--help/-h:      show this message
--no-color:     disable color formatting
--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl><h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>distrobox-list
    </pre> </dd>
</dl>
<p>You can also use environment variables to specify container manager</p>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER=&quot;docker&quot; distrobox-list
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER
DBX_SUDO_PROGRAM
    </pre> [IMAGE: <a href="https://user-images.githubusercontent.com/598882/147831082-24b5bc2e-b47e-49ac-9b1a-a209478c9705.png">image</a>] image</dd>
</dl>
