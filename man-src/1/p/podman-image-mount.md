---
title: "podman-image-mount(1)"
name: "podman-image-mount"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-mount/"
description: "podman-image-mount – Mount an image's root filesystem"
---

<p>podman-image-mount – Mount an image's root filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman image mount [options] [image ...]</code></pre><h2>DESCRIPTION</h2>
<p>Mounts the specified images' root file system in a location which can be accessed from the host, and returns its location.</p>

<p>The <b>podman image mount</b> command without any arguments lists all of the currently mounted images.</p>

<p>Rootless mode only supports mounting VFS driver, unless podman is run in a user namespace. Use the <b>podman unshare</b> command to enter the user namespace. All other storage drivers fail to mount.</p>
 <h2>RETURN VALUE</h2>
<p>The location of the mounted file system. On error an empty string and errno is returned.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Mount all images.</p>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Print the mounted images in specified format (json).</p>
 <h2>EXAMPLES</h2>
<p>Mount multiple images. Note: In rootless mode, image mounting works only after executing the podman unshare command to enter the user namespace.</p>

<pre>podman image mount fedora ubi8-init
/var/lib/containers/storage/overlay/f3ac502d97b5681989dff84dfedc8354239bcecbdc2692f9a639f4e080a02364/merged
/var/lib/containers/storage/overlay/0ff7d7ca68bed1ace424f9df154d2dd7b5a125c19d887f17653cbcd5b6e30ba1/merged
</pre>

<p>List mounted images:</p>

<pre>podman image mount
registry.fedoraproject.org/fedora:latest /var/lib/containers/storage/overlay/f3ac502d97b5681989dff84dfedc8354239bcecbdc2692f9a639f4e080a02364/merged
registry.access.redhat.com/ubi8-init:latest /var/lib/containers/storage/overlay/0ff7d7ca68bed1ace424f9df154d2dd7b5a125c19d887f17653cbcd5b6e30ba1/merged
</pre>

<p>List mounted images in JSON format:</p>

<pre>podman image mount --format json
[
 {
  &quot;id&quot;: &quot;00ff39a8bf19f810a7e641f7eb3ddc47635913a19c4996debd91fafb6b379069&quot;,
  &quot;Names&quot;: [
   &quot;sha256:58de585a231aca14a511347bc85b912a6f000159b49bc2b0582032911e5d3a6c&quot;
  ],
  &quot;Repositories&quot;: [
   &quot;registry.fedoraproject.org/fedora:latest&quot;
  ],
  &quot;mountpoint&quot;: &quot;/var/lib/containers/storage/overlay/0ccfac04663bbe8813b5f24502ee0b7371ce5bf3c5adeb12e4258d191c2cf7bc/merged&quot;
 },
 {
  &quot;id&quot;: &quot;bcc2dc9a261774ad25a15e07bb515f9b77424266abf2a1252ec7bcfed1dd0ac2&quot;,
  &quot;Names&quot;: [
   &quot;sha256:d5f260b2e51b3ee9d05de1c31d261efc9af28e7d2d47cedf054c496d71424d63&quot;
  ],
  &quot;Repositories&quot;: [
   &quot;registry.access.redhat.com/ubi8-init:latest&quot;
  ],
  &quot;mountpoint&quot;: &quot;/var/lib/containers/storage/overlay/d66b58e3391ea8ce4c81316c72e22b332618f2a28b461a32ed673e8998cdaeb8/merged&quot;
 }
]
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-image(1)</b>, <b>podman-image-unmount(1)</b>, <b>podman-unshare(1)</b>, <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b></p>
