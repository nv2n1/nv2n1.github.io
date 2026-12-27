---
title: "podman-system-reset(1)"
name: "podman-system-reset"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-reset/"
description: "podman-system-reset – Reset storage back to initial state"
---

<p>podman-system-reset – Reset storage back to initial state</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system reset [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman system reset</b> removes all pods, containers, images, networks and volumes, and machines. It also removes the configured graphRoot and runRoot directories. Make sure these are not set to some important directory.</p>

<p>This command must be run <b>before</b> changing any of the following fields in the <b>containers.conf</b> or <b>storage.conf</b> files: <b>driver</b>, <b>static_dir</b>, <b>tmp_dir</b> or <b>volume_path</b>.</p>

<p><b>podman system reset</b> reads the current configuration and attempts to remove all of the relevant configurations. If the administrator modified the configuration files first, <b>podman system reset</b> might not be able to clean up the previous storage.</p>

<p><b>podman system reset</b> does not restart podman.service and podman.socket systemd units. You may need to manually restart it after running this command.</p>
 <h2>OPTIONS</h2> <h3><b>--force</b>, <b>-f</b></h3>
<p>Do not prompt for confirmation</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<p>Reset all storage back to a clean initialized state.</p>

<pre>$ podman system reset
WARNING! This will remove:
        - all containers
        - all pods
        - all images
        - all networks
        - all build cache
        - all machines
        - all volumes
        - the graphRoot directory: /var/lib/containers/storage
        - the runRoot directory: /run/containers/storage
Are you sure you want to continue? [y/N] y
</pre>

<p>Force reset all storage back to a clean initialized state.</p>

<pre>$ podman system reset --force
</pre>
 <h3>Switching rootless user from VFS driver to overlay with fuse-overlayfs</h3>
<p>If the user ran rootless containers without having the <b>fuse-overlayfs</b> program installed, podman defaults to the <b>vfs</b> storage in their home directory. If they want to switch to use fuse-overlay, they must install the fuse-overlayfs package. The user needs to reset the storage to use overlayfs by default. Execute <b>podman system reset</b> as the user first to remove the VFS storage. Now the user can edit the <b>/etc/containers/storage.conf</b> to make any changes if necessary. If the system's default was already <b>overlay</b>, then no changes are necessary to switch to fuse-overlayfs. Podman looks for the existence of fuse-overlayfs to use it when set in the <b>overlay</b> driver, only falling back to vfs if the program does not exist. Users can run <b>podman info</b> to ensure Podman is using fuse-overlayfs and the overlay driver.</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b>, <b>fuse-overlayfs(1)</b>, <b>containers-storage.conf(5)</b></p>
 <h2>HISTORY</h2>
<p>November 2019, Originally compiled by Dan Walsh (dwalsh at redhat dot com)</p>
