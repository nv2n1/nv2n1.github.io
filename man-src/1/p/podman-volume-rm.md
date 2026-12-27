---
title: "podman-volume-rm(1)"
name: "podman-volume-rm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-volume-rm/"
description: "podman-volume-rm – Remove one or more volumes"
---

<p>podman-volume-rm – Remove one or more volumes</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman volume rm [options] volume [...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes one or more volumes. Only volumes that are not being used are removed. If a volume is being used by a container, an error is returned unless the <b>--force</b> flag is being used. To remove all volumes, use the <b>--all</b> flag. Volumes can be removed individually by providing their full name or a unique partial name.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Remove all volumes.</p>
 <h3><b>--force</b>, <b>-f</b></h3>
<p>Remove a volume by force. If it is being used by containers, the containers are removed first.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement</p>
 <h3><b>--time</b>, <b>-t</b>=<i>seconds</i></h3>
<p>Seconds to wait before forcibly stopping running containers that are using the specified volume. The --force option must be specified to use the --time option. Use -1 for infinite wait.</p>
 <h2>EXAMPLES</h2>
<p>Remove multiple specified volumes.</p>

<pre>$ podman volume rm myvol1 myvol2
</pre>

<p>Remove all volumes.</p>

<pre>$ podman volume rm --all
</pre>

<p>Remove the specified volume even if it is in use. Note, this removes all containers using the volume.</p>

<pre>$ podman volume rm --force myvol
</pre>
 <h2>Exit Status</h2>
<p><b>0</b> All specified volumes removed</p>

<p><b>1</b> One of the specified volumes did not exist, and no other failures</p>

<p><b>2</b> One of the specified volumes is being used by a container</p>

<p><b>125</b> The command fails for any other reason</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-volume(1)</b></p>
 <h2>HISTORY</h2>
<p>November 2018, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>
