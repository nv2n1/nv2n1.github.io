---
title: "distrobox-host-exec(1)"
name: "distrobox-host-exec"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distrobox-host-exec/"
description: "distrobox-host-exec lets one execute command on the host, while inside of a container."
---

<dl> 
 
<dd> <pre>distrobox-host-exec
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-host-exec lets one execute command on the host, while inside of a container.</p>
<p>Under the hood, distrobox-host-exec uses host-spawn a project that lets us execute commands back on the host. If the tool is not found the user will be prompted to install it.</p> <h2>SYNOPSIS</h2>
<p>Just pass to “distrobox-host-exec” any command and all its arguments, if any.</p><dl> 
 
<dd> <pre>--help/-h:      show this message
--verbose/-v:       show more verbosity
--version/-V:       show version
--yes/-Y:       Automatically answer yes to prompt:
                            host-spawn will be installed on the guest system
                            if host-spawn is not detected.
                            This behaviour is default when running in a non-interactive shell.
    </pre> </dd>
</dl><p>If no command is provided, it will execute “$SHELL”.</p><p>Alternatively, you can symlink a command name to distrobox-host-exec and then call that command by its name on the host, while inside of a container.</p><h2>EXAMPLES</h2> <h3>Run individual commands</h3>
<dl> 
 
<dd> <pre>distrobox-host-exec ls
distrobox-host-exec bash -l
distrobox-host-exec flatpak run org.mozilla.firefox
distrobox-host-exec podman ps -a
    </pre> </dd>
</dl> <h3>Drop into host shell</h3>
<dl> 
 
<dd> <pre>~$: distrobox-host-exec # No command, executes &quot;$SHELL&quot; on the host
~$: distrobox-host-exec # This command now runs on the host
You must run  distrobox-host-exec inside a container!
    </pre> </dd>
</dl> <h3>Symlinking host commands</h3>
<p>Use the host command name to create a symlink to distrobox-host-exec. You can then call the host command from within the container.</p>
<dl> 
 
<dd> <pre>~$: git # We do not have git in the container
bash: git: command not found
~$: sudo ln -s /usr/bin/distrobox-host-exec /usr/local/bin/git
~$: git version
git version 2.51.1
    </pre> </dd>
</dl>
<p>You can control podman on the host from within the container as follows:</p>
<dl> 
 
<dd> <pre>~$: ln -s /usr/bin/distrobox-host-exec /usr/local/bin/podman
~$: ls -l /usr/local/bin/podman
lrwxrwxrwx. 1 root root 51 Jul 11 19:26 /usr/local/bin/podman -&gt; /usr/bin/distrobox-host-exec
~$: podman version
...this is executed on host...
    </pre> </dd>
</dl>
