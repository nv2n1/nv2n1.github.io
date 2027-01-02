---
title: "buildah-unshare(1)"
name: "buildah-unshare"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-unshare/"
description: "buildah-unshare – Run a command inside of a modified user namespace."
---

<p>buildah-unshare – Run a command inside of a modified user namespace.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah unshare [options] [--] [command]</code></pre><h2>DESCRIPTION</h2>
<p>Launches a process (by default, <i>$SHELL</i>) in a new user namespace. The user namespace is configured so that the invoking user's UID and primary GID appear to be UID 0 and GID 0, respectively. Any ranges which match that user and group in /etc/subuid and /etc/subgid are also mapped in as themselves with the help of the <i><a href="/docs/linux/man/1-newuidmap/">newuidmap</a>(1)</i> and <i><a href="/docs/linux/man/1-newgidmap/">newgidmap</a>(1)</i> helpers.</p>

<p>buildah unshare is useful for troubleshooting unprivileged operations and for manually clearing storage and other data related to images and containers.</p>

<p>It is also useful if you want to use the <b>buildah mount</b> command. If an unprivileged user wants to mount and work with a container, then they need to execute buildah unshare. Executing <b>buildah mount</b> fails for unprivileged users unless the user is running inside a <b>buildah unshare</b> session.</p>
 <h2>OPTIONS</h2>
<p><b>--mount</b>, <b>-m</b> [<i>VARIABLE=]containerNameOrID</i></p>

<p>Mount the <i>containerNameOrID</i> container while running <i>command</i>, and set the environment variable <i>VARIABLE</i> to the path of the mountpoint. If <i>VARIABLE</i> is not specified, it defaults to <i>containerNameOrID</i>, which may not be a valid name for an environment variable.</p>
 <h2>EXAMPLE</h2>
<p>buildah unshare id</p>

<p>buildah unshare pwd</p>

<p>buildah unshare cat /proc/self/uid_map /proc/self/gid_map</p>

<p>buildah unshare rm -fr $HOME/.local/share/containers/storage /run/user/`id -u`/run</p>

<p>buildah unshare --mount containerID sh -c 'cat ${containerID}/etc/os-release'</p>

<p>buildah unshare --mount root=containerID sh -c 'cat ${root}/etc/os-release'</p>

<p>If you want to use buildah with a 'mount' command then you can create a script that looks something like:</p>

<pre>cat &gt; buildah-script.sh &lt;&lt; _EOF
#!/bin/bash
ctr=$(buildah from scratch)
mnt=$(buildah mount $ctr)
dnf -y install --installroot=$mnt --use-host-config --setopt &quot;*.countme=false&quot; PACKAGES
dnf -y clean all --installroot=$mnt
buildah config --entrypoint=&quot;/bin/PACKAGE&quot; --env &quot;FOO=BAR&quot; $ctr
buildah commit $ctr imagename
buildah unmount $ctr
_EOF
chmod +x buildah-script.sh
</pre>

<p>Then execute it with:</p>

<pre>buildah unshare ./buildah-script.sh
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-mount(1), <a href="/docs/linux/man/7-namespaces/">namespaces</a>(7), <a href="/docs/linux/man/1-newuidmap/">newuidmap</a>(1), <a href="/docs/linux/man/1-newgidmap/">newgidmap</a>(1), <a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a>(7)</p>
