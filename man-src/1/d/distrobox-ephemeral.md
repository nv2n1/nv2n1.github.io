---
title: "distrobox-ephemeral(1)"
name: "distrobox-ephemeral"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distrobox-ephemeral/"
description: "distrobox-ephemeral creates a temporary distrobox that is automatically destroyed when the command is terminated."
---

<dl> 
 
<dd> <pre>distrobox ephemeral
distrobox-ephemeral
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-ephemeral creates a temporary distrobox that is automatically destroyed when the command is terminated.</p> <h2>SYNOPSIS</h2>
<p>distrobox ephemeral</p><dl> 
 
<dd> <pre>--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--verbose/-v:       show more verbosity
--help/-h:      show this message
--/-e:          end arguments execute the rest as command to execute at login   default: default ${USER}'s shell
--version/-V:       show version
    </pre> </dd>
</dl><h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>distrobox-ephemeral --image alpine:latest -- cat /etc/os-release
distrobox-ephemeral --root --verbose --image alpine:latest --volume /opt:/opt
    </pre> </dd>
</dl>
<p>You can also use flags from <b>distrobox-create</b> to customize the ephemeral container to run.</p> <h2>SEE ALSO</h2>
<dl> 
 
<dd> <pre>distrobox-create --help
man distrobox-create
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
 
<dd> <pre>distrobox-ephemeral calls distrobox-create, SEE ALSO distrobox-create(1) for
a list of supported environment variables to use.
    </pre> </dd>
</dl>
