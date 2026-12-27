---
title: "pam_cgfs(8)"
name: "pam_cgfs"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_cgfs/"
description: "pam_cgfs – cgroup management for unprivileged LXC containers."
---

<p>pam_cgfs – cgroup management for unprivileged LXC containers.</p> <h2>SYNOPSIS</h2>
<pre><code>pam_cgfs.so
{-c kernel_controller,name=named_controller}</code></pre><h2>DESCRIPTION</h2>
<p>LXC has supported fully unprivileged containers since LXC 1.0. Fully unprivileged containers are the safest containers and are run by normal (non-root) users. This is achieved by using user namespaces by mapping between a range of UIDs and GIDs on the host to a different (unprivileged) range of UIDs and GIDs in the container. That means the uid 0 (root) in the container is mapped to an unprivileged user id (something like 1000000) outside of the container and only has rights on resources that it owns itself.</p>
<p>Cgroup management of fully unprivileged containers means restricting the resources used by these containers like limiting the CPU usage of a container, or the number of processes it is allowed to spawn, or the memory it is allowed to consume. It is clear that the fully unprivileged containers are run by normal users and there is a need to limit and manage resource consumption among the containers. But unprivileged cgroup management is not easy with most init systems. So, the pam_cgfs.so came into existence.</p>
<p>The <b>pam_cgfs.so</b> module can handle pure cgroupfs v1 (<i>/sys/fs/cgroup/$controller</i>) and mixed mounts, where some controllers are mounted in a standard cgroupfs v1 hierarchy (<i>/sys/fs/cgroup/$controller</i>) and others in cgroupfs v2 hierarchy (<i>/sys/fs/cgroup/unified</i>). Writeable cgroups are either created for all controllers or, if specified, for only controllers listed as arguments on the command line. Pure cgroup v2 mount is not covered by the pam_cgfs.so module.</p>
<p>The cgroup created <i>user/$user/n</i> will be for the nth session under cgroup kernel controller hierarchy.</p>
<p>Systems with a systemd init system are treated specifically, both with respect to cgroupfs v1 and cgroupfs v2. For both, cgroupfs v1 and cgroupfs v2, the module checks whether systemd already placed the user in a cgroup it created <i>user.slice/user-$uid/session-n.scope</i> <i></i>by checking whether $uid == login uid. If so, the login user chown the <i>session-n.scope</i>, else a cgroup is created as outlined above (<i>user/$user/n</i>) and chown it to login uid. If the init system has already placed the login user inside a session specific group, the <b>pam_cgfs.so</b> module is smart enough to detect it and re-use the cgroup.</p>
<p>In essence, the <b>pam_cgfs.so</b> module takes care of placing unprivileged (non-root) users into writable cgroups at login and also cleaning up these cgroup hierarchies on logout, so they are free to delegate resources to containers as needed that have been provided to them.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>controller-list</i></dt> 
<dd>Takes a string argument which sets the list of kernel controllers and named controllers delimited by commas in-between “,”. Named controllers need to be specified in the form “name=$namedcontroller”. Can use “all” enable all cgroup resource controller hierarchies. Specifying “all” and other controllers explicitly returns PAM_SESSION_ERR.</dd>
</dl> <h2>MODULE TYPES PROVIDED</h2>
<p>Only <b>session</b> module type is provided (and needed).</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>PAM_SUCCESS</dt> 
<dd>Writeable cgroups have been created for the user.</dd> 
<dt>PAM_SESSION_ERR</dt> 
<dd>Failed to create writable cgroups for the user.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/pam.d/common-session{,-noninteractive}</dt> 
<dd>Default configuration is added at the end of these files.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>session optional	pam_cgfs.so -c freezer,memory,named=systemd
# default configuration
# user writable cgroups are created under freezer, memory and named cgroup systemd hierarchies.
# /sys/fs/cgroup/$controller/user/$user/n for freezer,memory.
# /sys/fs/cgroup/systemd/user.slice/user-$uid/session-n.scope for systemd.
session optional	pam_cgfs.so -c all
# user writable cgroups are created under all cgroup controllers.
session optional	pam_cgfs.so -c all,memory,freezer
# invalid argument and returns PAM_SESSION_ERR
    </pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/7-cgroups/">cgroups</a></b>(7), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7), <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8)</p>
