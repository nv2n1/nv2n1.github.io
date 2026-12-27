---
title: "containers-mounts.conf(5)"
name: "containers-mounts-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containers-mounts-conf/"
description: "containers-mounts.conf – configuration file for default mounts in containers"
---

<p>containers-mounts.conf – configuration file for default mounts in containers</p>
 <h2>DESCRIPTION</h2>
<p>The mounts.conf file specifies volume mount directories that are automatically mounted inside containers. Container processes can then use this content. Usually these directories are used for passing secrets or credentials required by the package software to access remote package repositories. Note that for security reasons, tools adhering to the mounts.conf are expected to copy the contents instead of bind mounting the paths from the host.</p>
 <h2>FORMAT</h2>
<p>The format of the mounts.conf is the volume format <b>/SRC:/DEST</b>, one mount per line. For example, a mounts.conf with the line <b>/usr/share/secrets:/run/secrets</b> would cause the contents of the <b>/usr/share/secrets</b> directory on the host to be mounted on the <b>/run/secrets</b> directory inside the container. Setting mountpoints allows containers to use the files of the host, for instance, to use the host's subscription to some enterprise Linux distribution.</p>
 <h2>FILES</h2>
<p>Some distributions may provide a <b>/usr/share/containers/mounts.conf</b> file to provide default mounts, but users can create a <b>/etc/containers/mounts.conf</b>, to specify their own special volumes to mount in the container. When Podman runs in rootless mode, the file <b>$HOME/.config/containers/mounts.conf</b> will override the default if it exists.</p>
 <h2>HISTORY</h2>
<p>Aug 2018, Originally compiled by Valentin Rothberg vrothberg@suse.com ⟨mailto:vrothberg@suse.com⟩</p>
