---
title: "toolbox-init-container(1)"
name: "toolbox-init-container"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toolbox-init-container/"
description: "toolbox-init-container – Initialize a running container"
---

<p>toolbox-init-container – Initialize a running container</p>
 <h2>SYNOPSIS</h2>
<pre><code>toolbox init-container --gid GID
--home HOME
--home-link
--media-link
--mnt-link
--monitor-host
--shell SHELL
--uid UID
--user USER</code></pre><h2>DESCRIPTION</h2>
<p>Initializes a newly created container that's running. It is primarily meant to be used as the entry point for all toolbox containers, and must be run inside the container that's to be initialized. It is not expected to be directly invoked by humans, and cannot be used on the host.</p>

<p>A key feature of toolbox containers is their entry point, the <b>toolbox</b> <b>init-container</b> command.</p>

<p>OCI containers are inherently immutable. Configuration options passed through <b>podman create</b> are baked into the definition of the OCI container, and can't be changed later. This means that changes and improvements made in newer versions of Toolbox can't be applied to pre-existing toolbox containers created by older versions of Toolbox. This is avoided by using the entry point to configure the container at runtime.</p>

<p>The entry point of a toolbox container customizes the container to fit the current user by ensuring that it has a user that matches the one on the host, and grants it <b>sudo</b> and <b>root</b> access.</p>

<p>Crucial configuration files, such as <b>/etc/host.conf</b>, <b>/etc/hosts</b>, <b>/etc/localtime</b>, <b>/etc/resolv.conf</b> and <b>/etc/timezone</b>, inside the container are kept synchronized with the host. The entry point also bind mounts various subsets of the host's filesystem hierarchy to their corresponding locations inside the container to provide seamless integration with the host. This includes <b>/run/libvirt</b>, <b>/run/systemd/journal</b>, <b>/run/udev/data</b>, <b>/var/lib/libvirt</b>, <b>/var/lib/systemd/coredump</b>, <b>/var/log/journal</b> and others.</p>

<p>On some host operating systems, important paths like <b>/home</b>, <b>/media</b> or <b>/mnt</b> are symbolic links to other locations. The entry point ensures that paths inside the container match those on the host, to avoid needless confusion.</p>
 <h2>OPTIONS</h2>
<p>The following options are understood:</p>

<p><b>--gid</b> GID</p>

<p>Pass GID as the user's numerical group ID from the host to the toolbox container.</p>

<p><b>--home</b> HOME</p>

<p>Create a user inside the toolbox container whose login directory is HOME. This option is required.</p>

<p><b>--home-link</b></p>

<p>Make <b>/home</b> a symbolic link to <b>/var/home</b>.</p>

<p><b>--media-link</b></p>

<p>Make <b>/media</b> a symbolic link to <b>/run/media</b>.</p>

<p><b>--mnt-link</b></p>

<p>Make <b>/mnt</b> a symbolic link to <b>/var/mnt</b>.</p>

<p><b>--monitor-host</b></p>

<p>Ensures that certain configuration files inside the toolbox container are kept synchronized with their counterparts on the host, and bind mounts some paths from the host's file system into the container.</p>

<p>The synchronized files are:</p>
<ul> <li><b>/etc/host.conf</b></li> <li><b>/etc/hosts</b></li> <li><b>/etc/localtime</b></li> <li><b>/etc/resolv.conf</b></li> <li><b>/etc/timezone</b>  </li>
</ul>
<p>The bind mounted paths are:</p>
<ul> <li><b>/etc/machine-id</b></li> <li><b>/run/libvirt</b></li> <li><b>/run/systemd/journal</b></li> <li><b>/run/systemd/resolve</b></li> <li><b>/run/udev/data</b></li> <li><b>/tmp</b></li> <li><b>/var/lib/flatpak</b></li> <li><b>/var/lib/libvirt</b></li> <li><b>/var/lib/systemd/coredump</b></li> <li><b>/var/log/journal</b></li> <li><b>/var/mnt</b>  </li>
</ul>
<p><b>--shell</b> SHELL</p>

<p>Create a user inside the toolbox container whose login shell is SHELL. This option is required.</p>

<p><b>--uid</b> UID</p>

<p>Create a user inside the toolbox container whose numerical user ID is UID. This option is required.</p>

<p><b>--user</b> USER</p>

<p>Create a user inside the toolbox container whose login name is LOGIN. This option is required.</p>
 <h2>SEE ALSO</h2>
<p><b>toolbox(1)</b>, <b><a href="/docs/linux/man/1-podman/">podman</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-create/">podman-create</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-start/">podman-start</a>(1)</b></p>
