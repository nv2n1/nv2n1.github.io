---
title: "distrobox-rm(1)"
name: "distrobox-rm"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distrobox-rm/"
description: "distrobox-rm delete one of the available distroboxes."
---

<dl> 
 
<dd> <pre>distrobox rm
distrobox-rm
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-rm delete one of the available distroboxes.</p> <h2>SYNOPSIS</h2>
<p>distrobox rm</p><dl> 
 
<dd> <pre>--all/-a:       delete all distroboxes
--force/-f:     force deletion
--rm-home:      remove the mounted home if it differs from the host user's one
--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--help/-h:      show this message
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl><h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>distrobox-rm container-name [--force] [--all]
    </pre> </dd>
</dl>
<p>You can also use environment variables to specify container manager and name:</p>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER=&quot;docker&quot; DBX_CONTAINER_NAME=test-alpine distrobox-rm
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER
DBX_CONTAINER_NAME
DBX_NON_INTERACTIVE
DBX_SUDO_PROGRAM
    </pre> </dd>
</dl>
