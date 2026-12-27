---
title: "podman-unshare(1)"
name: "podman-unshare"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-unshare/"
description: "podman-unshare – Run a command inside of a modified user namespace"
---

<p>podman-unshare – Run a command inside of a modified user namespace</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman unshare [options] [command]</code></pre><h2>DESCRIPTION</h2>
<p>Launches a process (by default, <i>$SHELL</i>) in a new user namespace. The user namespace is configured so that the invoking user's UID and primary GID appear to be UID 0 and GID 0, respectively. Any ranges which match that user and group in <b>/etc/subuid</b> and <b>/etc/subgid</b> are also mapped in as themselves with the help of the <i><a href="/docs/linux/man/1-newuidmap/">newuidmap</a>(1)</i> and <i><a href="/docs/linux/man/1-newgidmap/">newgidmap</a>(1)</i> helpers.</p>

<p><b>podman unshare</b> is useful for troubleshooting unprivileged operations and for manually clearing storage and other data related to images and containers.</p>

<p>It is also useful to use the <b>podman mount</b> command. If an unprivileged user wants to mount and work with a container, then they need to execute <b>podman unshare</b>. Executing <b>podman mount</b> fails for unprivileged users unless the user is running inside a <b>podman unshare</b> session.</p>

<p>The unshare session defines two environment variables:</p>
<ul> <li><b>CONTAINERS_GRAPHROOT</b>: the path to the persistent container's data.</li> <li><b>CONTAINERS_RUNROOT</b>: the path to the volatile container's data.  </li>
</ul>
<p><i>IMPORTANT: This command is not available with the remote Podman client.</i></p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--rootless-netns</b></h3>
<p>Join the rootless network namespace used for netavark networking. It can be used to connect to a rootless container via IP address (bridge networking). This is otherwise not possible from the host network namespace.</p>
 <h2>Exit Codes</h2>
<p>The exit code from <b>podman unshare</b> gives information about why the container failed to run or why it exited. When <b>podman unshare</b> commands exit with a non-zero code, the exit codes follow the <b>chroot</b> standard, see below:</p>

<p><b>125</b> The error is with podman <b></b><i>itself</i><b></b><i></i></p>

<pre>$ podman unshare --foo; echo $?
Error: unknown flag: --foo
125
</pre>

<p><b>126</b> Executing a <i>contained command</i> and the <i>command</i> cannot be invoked</p>

<pre>$ podman unshare /etc; echo $?
Error: fork/exec /etc: permission denied
126
</pre>

<p><b>127</b> Executing a <i>contained command</i> and the <i>command</i> cannot be found</p>

<pre>$ podman unshare foo; echo $?
Error: fork/exec /usr/bin/bogus: no such file or directory
127
</pre>

<p><b>Exit code</b> <i>contained command</i> exit code</p>

<pre>$ podman unshare /bin/sh -c 'exit 3'; echo $?
3
</pre>
 <h2>EXAMPLE</h2>
<p>Execute specified command in rootless user namespace:</p>

<pre>$ podman unshare id
uid=0(root) gid=0(root) groups=0(root),65534(nobody)
</pre>

<p>Show user namespace mappings for rootless containers:</p>

<pre>$ podman unshare cat /proc/self/uid_map /proc/self/gid_map
         0       1000          1
         1      10000      65536
         0       1000          1
         1      10000      65536
</pre>

<p>Show rootless netns information in user namespace for rootless containers:</p>

<pre>$ podman unshare --rootless-netns ip addr
1: lo: &lt;LOOPBACK,UP,LOWER_UP&gt; mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host
       valid_lft forever preferred_lft forever
2: tap0: &lt;BROADCAST,UP,LOWER_UP&gt; mtu 65520 qdisc fq_codel state UNKNOWN group default qlen 1000
    link/ether aa:8c:0b:73:98:f6 brd ff:ff:ff:ff:ff:ff
    inet 10.0.2.100/24 brd 10.0.2.255 scope global tap0
       valid_lft forever preferred_lft forever
    inet6 fd00::a88c:bff:fe73:98f6/64 scope global dynamic mngtmpaddr
       valid_lft 86389sec preferred_lft 14389sec
    inet6 fe80::a88c:bff:fe73:98f6/64 scope link
       valid_lft forever preferred_lft forever
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-mount(1)</b>, <b><a href="/docs/linux/man/7-namespaces/">namespaces</a>(7)</b>, <b><a href="/docs/linux/man/1-newuidmap/">newuidmap</a>(1)</b>, <b><a href="/docs/linux/man/1-newgidmap/">newgidmap</a>(1)</b>, <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a>(7)</b></p>
