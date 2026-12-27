---
title: "podman-rootless(7)"
name: "podman-rootless"
section: "7"
letter: "p"
url: "/docs/linux/man/7-podman-rootless/"
description: "podman-rootless"
---

<h2>Shortcomings of Rootless Podman</h2>
<p>The following list categorizes the known issues and irregularities with running Podman as a non-root user. Although currently functional, there is still a number of work items that are under consideration to be added. These proposed changes are in varying degrees of design and development.</p>

<p>Contributors are more than welcomed to help with this work. If you decide to carve off a piece and work on it, please create an issue in GitHub, and assign it to yourself. If you find other unexpected behavior with rootless Podman and feel it’s warranted, please feel free to update this document.</p>
<dl> 
<dt>•</dt> 
<dd>Podman can not create containers that bind to ports &lt; 1024.</dd>
</dl> <ul> <li>The kernel does not allow processes without CAP_NET_BIND_SERVICE to bind to low ports.</li> <li>You can modify the <b>net.ipv4.ip_unprivileged_port_start</b> sysctl to change the lowest port. For example <b>sysctl net.ipv4.ip_unprivileged_port_start=443</b> allows rootless Podman containers to bind to ports &gt;= 443.</li> <li>A proxy server, kernel firewall rule, or redirection tool such as redir may be used to redirect traffic from a privileged port to an unprivileged one (where a podman pod is bound) in a server scenario - where a user has access to the root account (or setuid on the binary would be an acceptable risk), but wants to run the containers as an unprivileged user for enhanced security and for a limited number of pre-known ports.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>As of Podman 5.0, pasta is the default networking tool. Since pasta copies the IP address of the main interface, connections to that IP from containers do not work. This means that unless you have more than one interface, inter-container connections cannot be made without explicitly passing a pasta network configuration, either in <b>containers.conf</b> or at runtime.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>If you previously had port forwards (ex. via -p 80:80) that other containers could access, you can either revert back to slirp4netns or use the solution (setting pasta options with 10.0.2.x IPs) posted here.</dd>
</dl> <ul> <li>“How To” documentation is patchy at best.</li> <li>If /etc/subuid and /etc/subgid are not set up for a user, then podman commands can easily fail</li>
</ul> <ul> <li>This can be a big issue on machines using Network Based Password information (FreeIPA, Active Directory, LDAP)</li> <li>We are working to get support for NSSWITCH on the /etc/subuid and /etc/subgid files.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>No cgroup V1 Support</dd>
</dl> <ul> <li>cgroup V1 does not safely support cgroup delegation.</li> <li>As of Fedora 31 defaults to cgroup V2, which has full support of rootless cgroup management. Note this requires the --cgroup-manager within rootless containers to use systemd, which new containers will get by default.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Some system unit configuration options do not work in the rootless container</dd>
</dl> <ul> <li>systemd fails to apply several options and failures are silently ignored (e.g. CPUShares, MemoryLimit). Should work on cgroup V2.</li> <li>Use of certain options will cause service startup failures (e.g. PrivateNetwork). The systemd services requiring <b>PrivateNetwork</b> can be made to work by passing <b>--cap-add SYS_ADMIN</b>, but the security implications should be carefully evaluated. In most cases, it's better to create an override.conf drop-in that sets <b>PrivateNetwork=no</b>. This also applies to containers run by root.</li>
</ul> <ul> <li>Can not share container images with CRI-O or other rootful users</li> <li>Difficult to use additional stores for sharing content</li> <li>Does not work on NFS or parallel filesystem homedirs (e.g. GPFS)</li>
</ul> <ul> <li>NFS and parallel filesystems enforce file creation on different UIDs on the server side and does not understand User Namespace.</li> <li>When a container root process like YUM attempts to create a file owned by a different UID, NFS Server/GPFS denies the creation.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Does not work with homedirs mounted with noexec/nodev</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>User can set up storage to point to other directories they can write to that are not mounted noexec/nodev</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Support for using native overlayfs as an unprivileged user is only available for Podman version &gt;= 3.1 on a Linux kernel version &gt;= 5.12, otherwise the slower <i>fuse-overlayfs</i> may be used.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>A few Linux distributions (e.g. Ubuntu) have supported even older Podman and Linux kernel versions by modifying the normal Linux kernel behaviour.</dd>
</dl> <ul> <li>Only other supported driver is VFS.</li> <li>Cannot use ping out of the box.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>(Can be fixed by setting sysctl on host)</dd>
</dl> <ul> <li>Requires new shadow-utils (not found in older (RHEL7/Centos7 distros) Should be fixed in RHEL7.7 release)</li> <li>A few commands do not work.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>mount/unmount (on fuse-overlay)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Only works if you enter the mount namespace with podman unshare</dd>
</dl> <ul> <li>podman stats (Works with cgroup V2 support)</li> <li>Checkpoint and Restore (CRIU requires root)</li> <li>Pause and Unpause (Works with cgroup V2 support)</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Issues with higher UIDs can cause builds to fail</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>If a build is attempting to use a UID that is not mapped into the user namespace mapping for a container, then builds will not be able to put the UID in an image.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Making device nodes within a container fails, even when running --privileged.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The kernel does not allow non root user processes (processes without CAP_MKNOD) to create device nodes. If a container needs to create device nodes, it must be run as root.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>When using --net=host with rootless containers, subsequent podman execs to that container will not join the host network namespace because it is owned by root.</dd>
</dl>
