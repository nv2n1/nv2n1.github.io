---
title: "podmansh(1)"
name: "podmansh"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podmansh/"
description: "podmansh – Execute login shell within the Podman podmansh container"
---

<p>podmansh – Execute login shell within the Podman <b>podmansh</b> container</p>
 <h2>SYNOPSIS</h2>
<pre><code>podmansh</code></pre><h2>DESCRIPTION</h2>
<p>Execute a user shell within a container when the user logs into the system. The container that the users get added to can be defined via a Podman Quadlet file. This user only has access to volumes and capabilities configured into the Quadlet file.</p>

<p>Administrators can create a Quadlet in /etc/containers/systemd/users, which systemd will start for all users when they log in. The administrator can create a specific Quadlet with the container name <b>podmansh</b>, then enable users to use the login shell /usr/bin/podmansh. These user login shells are automatically executed inside the <b>podmansh</b> container via Podman.</p>

<p>Optionally, the administrator can place Quadlet files in the /etc/containers/systemd/users/${UID} directory for a user. Only this UID will execute these Quadlet services when that user logs in.</p>

<p>The user is confined to the container environment via all of the security mechanisms, including SELinux. The only information that will be available from the system comes from volumes leaked into the container.</p>

<p>Systemd will automatically create the container when the user session is started. Systemd will take down the container when all connections to the user session are removed. This means users can log in to the system multiple times, with each session connected to the same container.</p>

<p>Administrators can use volumes to expose specific host data from the host system to the user, without the user being exposed to other parts of the system.</p>

<p>Timeout for podmansh can be set using the <b>podmansh_timeout</b> option in containers.conf.</p>
 <h2>Setup</h2>
<p>Create user login session using useradd while running as root.</p>

<pre># useradd -s /usr/bin/podmansh lockedu
# grep lockedu /etc/passwd
lockedu:x:4008:4008::/home/lockedu:/usr/bin/podmansh
</pre>

<p>Create a Podman Quadlet file that looks something like one of the following.</p>

<p>Fully locked down container, no access to host OS.</p>

<pre># USERID=$(id -u lockedu)
# mkdir -p /etc/containers/systemd/users/${USERID}
# cat &gt; /etc/containers/systemd/users/${USERID}/podmansh.container &lt;&lt; _EOF
[Unit]
Description=The podmansh container
After=local-fs.target
[Container]
Image=registry.fedoraproject.org/fedora
ContainerName=podmansh
UserNS=keep-id
RunInit=yes
DropCapability=all
NoNewPrivileges=true
Exec=sleep infinity
[Install]
RequiredBy=default.target
_EOF
</pre>

<p>Alternatively, while running as root, create a Quadlet where the user is allowed to become root within the user namespace. They can also permanently read/write content from their home directory which is volume mounted from the actual host's users account, rather than being inside of the container.</p>

<pre># useradd -s /usr/bin/podmansh confinedu
# grep confinedu /etc/passwd
confinedu:x:4009:4009::/home/confinedu:/usr/bin/podmansh
# USERID=$(id -u confinedu)
# mkdir -p /etc/containers/systemd/users/${USERID}
# cat &gt; /etc/containers/systemd/users/${USERID}/podmansh.container &lt;&lt; _EOF
[Unit]
Description=The podmansh container
After=local-fs.target
[Container]
Image=registry.fedoraproject.org/fedora
ContainerName=podmansh
UserNS=keep-id
RunInit=yes
Volume=%h/data:%h:Z
Exec=sleep infinity
[Service]
ExecStartPre=/usr/bin/mkdir -p %h/data
[Install]
RequiredBy=default.target
_EOF
</pre>

<p>Another example, while running as root, create a Quadlet where the users inside this container are allowed to execute containers with SELinux separation and able to read and write content in the $HOME/data directory.</p>

<pre># useradd -s /usr/bin/podmansh fullu
# grep fullu /etc/passwd
fullu:x:4010:4010::/home/fullu:/usr/bin/podmansh
# USERID=$(id -u fullu)
# mkdir -p /etc/containers/systemd/users/${USERID}
# cat &gt; /etc/containers/systemd/users/${USERID}/podmansh.container &lt;&lt; _EOF
[Unit]
Description=The podmansh container
After=local-fs.target
[Container]
Image=registry.fedoraproject.org/fedora
ContainerName=podmansh
UserNS=keep-id
RunInit=yes
PodmanArgs=--security-opt=unmask=/sys/fs/selinux   
	--security-opt=label=nested   
	--security-opt=label=user:container_user_u   
	--security-opt=label=type:container_user_t   
	--security-opt=label=role:container_user_r   
	--security-opt=label=level:s0-s0:c0.c1023
Volume=%h/data:%h:Z
WorkingDir=%h
Volume=/sys/fs/selinux:/sys/fs/selinux
Exec=sleep infinity
[Service]
ExecStartPre=/usr/bin/mkdir -p %h/data
[Install]
RequiredBy=default.target
_EOF
</pre>
 <h2>SEE ALSO</h2>
<p><b>containers.conf(5)</b> <b>⟨containers.conf.5.md⟩</b>, <b>podman(1)</b>, <b>podman-exec(1)</b>, <b>podman-systemd.unit(5)</b></p>
 <h2>HISTORY</h2>
<p>May 2023, Originally compiled by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩</p>
