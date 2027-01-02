---
title: "distrobox-stop(1)"
name: "distrobox-stop"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distrobox-stop/"
description: "distrobox-stop stop a running distrobox."
---

<dl> 
 
<dd> <pre>distrobox stop
distrobox-stop
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-stop stop a running distrobox.</p>
<p>Distroboxes are left running, even after exiting out of them, so that subsequent enters are really quick. This is how they can be stopped.</p> <h2>SYNOPSIS</h2>
<p>distrobox stop</p><dl> 
 
<dd> <pre>--all/-a:       stop all distroboxes
--yes/-Y:       non-interactive, stop without asking
--help/-h:      show this message
--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl><h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>distrobox-stop container-name1 container-name2
distrobox-stop container-name
distrobox-stop --all
    </pre> </dd>
</dl>
<p>You can also use environment variables to specify container manager and name:</p>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER=&quot;docker&quot; DBX_CONTAINER_NAME=test-alpine distrobox-stop
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER
DBX_CONTAINER_NAME
DBX_NON_INTERACTIVE
DBX_SUDO_PROGRAM
    </pre> </dd>
</dl>
