---
title: "distrobox-upgrade(1)"
name: "distrobox-upgrade"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distrobox-upgrade/"
description: "distrobox-upgrade will enter the specified list of containers and will perform an upgrade using the container’s package manager."
---

<dl> 
 
<dd> <pre>distrobox-upgrade
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-upgrade will enter the specified list of containers and will perform an upgrade using the container’s package manager.</p> <h2>SYNOPSIS</h2>
<p>distrobox upgrade</p><dl> 
 
<dd> <pre>--help/-h:      show this message
--all/-a:       perform for all distroboxes
--running:      perform only for running distroboxes
--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl><h2>EXAMPLES</h2>
<p>Upgrade all distroboxes</p>
<dl> 
 
<dd> <pre>distrobox-upgrade --all
    </pre> </dd>
</dl>
<p>Upgrade all running distroboxes</p>
<dl> 
 
<dd> <pre>distrobox-upgrade --all --running
    </pre> </dd>
</dl>
<p>Upgrade a specific distrobox</p>
<dl> 
 
<dd> <pre>distrobox-upgrade alpine-linux 
    </pre> </dd>
</dl>
<p>Upgrade a list of distroboxes</p>
<dl> 
 
<dd> <pre>distrobox-upgrade alpine-linux ubuntu22 my-distrobox123
    </pre> </dd>
</dl>
<p><b>Automatically update all distro</b></p>
<p>You can create a systemd service to perform distrobox-upgrade automatically, this example shows how to run it daily:</p>
<p>~/.config/systemd/user/distrobox-upgrade.service</p>
<dl> 
 
<dd> <pre>[Unit]
Description=distrobox-upgrade Automatic Update
[Service]
Type=simple
ExecStart=distrobox-upgrade --all
StandardOutput=null
    </pre> </dd>
</dl>
<p>~/.config/systemd/user/distrobox-upgrade.timer</p>
<dl> 
 
<dd> <pre>[Unit]
Description=distrobox-upgrade Automatic Update Trigger
[Timer]
OnBootSec=1h
OnUnitInactiveSec=1d
[Install]
WantedBy=timers.target
    </pre> </dd>
</dl>
<p>Then simply do a systemctl --user daemon-reload &amp;&amp; systemctl --user enable --now distrobox-upgrade.timer</p>
