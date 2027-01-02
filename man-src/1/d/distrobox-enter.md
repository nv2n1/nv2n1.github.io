---
title: "distrobox-enter(1)"
name: "distrobox-enter"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distrobox-enter/"
description: "distrobox-enter takes care of entering the container with the name specified."
---

<dl> 
 
<dd> <pre>distrobox enter
distrobox-enter
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-enter takes care of entering the container with the name specified. Default command executed is your SHELL, but you can specify different shells or entire commands to execute. If using it inside a script, an application, or a service, you can specify the –headless mode to disable tty and interactivity.</p> <h2>SYNOPSIS</h2>
<p>distrobox enter</p><dl> 
 
<dd> <pre>--name/-n:      name for the distrobox                      default: my-distrobox
--/-e:          end arguments execute the rest as command to execute at login   default: default ${USER}'s shell
--no-tty/-T:        do not instantiate a tty
--no-workdir/-nw:   always start the container from container's home directory
--additional-flags/-a:  additional flags to pass to the container manager command
--help/-h:      show this message
--root/-r:      launch podman/docker/lilipod with root privileges. Note that if you need root this is the preferred
            way over &quot;sudo distrobox&quot; (note: if using a program other than 'sudo' for root privileges is necessary,
            specify it through the DBX_SUDO_PROGRAM env variable, or 'distrobox_sudo_program' config variable)
--dry-run/-d:       only print the container manager command generated
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl><h2>EXAMPLES</h2>
<p>Enter a distrobox named “example”</p>
<dl> 
 
<dd> <pre>distrobox-enter example
    </pre> </dd>
</dl>
<p>Enter a distrobox specifying a command</p>
<dl> 
 
<dd> <pre>distrobox-enter --name fedora-toolbox-35 -- bash -l
distrobox-enter my-alpine-container -- sh -l
    </pre> </dd>
</dl>
<p>Use additional podman/docker/lilipod flags while entering a distrobox</p>
<dl> 
 
<dd> <pre>distrobox-enter --additional-flags &quot;--preserve-fds&quot; --name test -- bash -l
    </pre> </dd>
</dl>
<p>Specify additional environment variables while entering a distrobox</p>
<dl> 
 
<dd> <pre>distrobox-enter --additional-flags &quot;--env MY_VAR=value&quot; --name test -- bash -l
MY_VAR=value distrobox-enter --additional-flags &quot;--preserve-fds&quot; --name test -- bash -l
    </pre> </dd>
</dl>
<p>You can also use environment variables to specify container manager and container name:</p>
<dl> 
 
<dd> <pre>DBX_CONTAINER_MANAGER=&quot;docker&quot; DBX_CONTAINER_NAME=test-alpine distrobox-enter
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
 
<dd> <pre>DBX_CONTAINER_NAME
DBX_CONTAINER_MANAGER
DBX_SKIP_WORKDIR
DBX_SUDO_PROGRAM
    </pre> </dd>
</dl> <h2>EXTRA</h2>
<p>This command is used to enter the distrobox itself. Personally, I just create multiple profiles in my gnome-terminal to have multiple distros accessible.</p>
<p>The --additional-flags or -a is useful to modify default command when executing in the container. For example:</p>
<dl> 
 
<dd> <pre>distrobox enter -n dev-arch --additional-flags &quot;--env my_var=test&quot; -- printenv &amp;| grep my_var
my_var=test
    </pre> </dd>
</dl>
<p>This is possible also using normal env variables:</p>
<dl> 
 
<dd> <pre>my_var=test distrobox enter -n dev-arch --additional-flags -- printenv &amp;| grep my_var
my_var=test
    </pre> </dd>
</dl>
<p>If you’d like to enter a rootful container having distrobox use a program other than `sudo' to run podman/docker/lilipod as root, such as `pkexec' or `doas', you may specify it with the DBX_SUDO_PROGRAM environment variable. For example, to use `doas' to enter a rootful container:</p>
<dl> 
 
<dd> <pre>DBX_SUDO_PROGRAM=&quot;doas&quot; distrobox enter -n container --root
    </pre> </dd>
</dl>
<p>Additionally, in one of the config file paths that distrobox supports, such as ~/.distroboxrc, you can also append the line distrobox_sudo_program=&quot;doas&quot; (for example) to always run distrobox commands involving rootful containers using `doas'.</p>
