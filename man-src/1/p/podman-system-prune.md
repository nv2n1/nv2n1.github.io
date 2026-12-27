---
title: "podman-system-prune(1)"
name: "podman-system-prune"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-prune/"
description: "podman-system-prune – Remove all unused pods, containers, images, networks, and volume data"
---

<p>podman-system-prune – Remove all unused pods, containers, images, networks, and volume data</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system prune [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman system prune</b> removes all unused containers (both dangling and unreferenced), build containers, pods, networks, and optionally, volumes from local storage.</p>

<p>Use the <b>--all</b> option to delete all unused images. Unused images are dangling images as well as any image that does not have any containers based on it.</p>

<p>By default, volumes are not removed to prevent important data from being deleted if there is currently no container using the volume. Use the <b>--volumes</b> flag when running the command to prune volumes as well.</p>

<p>By default, build containers are not removed to prevent interference with builds in progress. Use the <b>--build</b> flag when running the command to remove build containers as well.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Recursively remove all unused pods, containers, images, networks, and volume data. (Maximum 50 iterations.)</p>
 <h3><b>--build</b></h3>
<p>Removes any build containers that were created during the build, but were not removed because the build was unexpectedly terminated.</p>

<p>Note: <b>This is not safe operation and should be executed only when no builds are in progress. It can interfere with builds in progress.</b></p>
 <h3><b>--external</b></h3>
<p>Tries to clean up remainders of previous containers or layers that are not references in the storage json files. These can happen in the case of unclean shutdowns or regular restarts in transient storage mode.</p>

<p>However, when using transient storage mode, the Podman database does not persist. This means containers leave the writable layers on disk after a reboot. When using a transient store, it is recommended that the <b>podman system prune --external</b> command is run during boot.</p>

<p>This option is incompatible with <b>--all</b> and <b>--filter</b> and drops the default behaviour of removing unused resources.</p>
 <h3><b>--filter</b>=<i>filters</i></h3>
<p>Provide filter values.</p>

<p>The <i>filters</i> argument format is of <b>key=value</b>. If there is more than one <i>filter</i>, then pass multiple OPTIONS: <b>--filter</b> <i>foo=bar</i> <b>--filter</b> <i>bif=baz</i>.</p>

<p>Supported filters:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Filter</b></td> <td><b>Description</b></td> </tr> <tr> <td>label</td> <td>Only remove containers and images, with (or without, in the case of label!=[...] is used) the specified labels.</td> </tr> <tr> <td>until</td> <td>Only remove containers and images created before given timestamp.</td> </tr>
</table>

<p>The <b>label</b> <i>filter</i> accepts two formats. One is the <b>label</b>=<i>key</i> or <b>label</b>=<i>key</i>=<i>value</i>, which removes containers and images with the specified labels. The other format is the <b>label!</b>=<i>key</i> or <b>label!</b>=<i>key</i>=<i>value</i>, which removes containers and images without the specified labels.</p>

<p>The <b>until</b> <i>filter</i> can be Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the machine’s time.</p>
 <h3><b>--force</b>, <b>-f</b></h3>
<p>Do not prompt for confirmation</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--volumes</b></h3>
<p>Prune volumes currently unused by any container</p>
 <h2>EXAMPLES</h2>
<p>Prune all containers, pods, networks and dangling images.</p>

<pre>$ podman system prune
WARNING! This command removes:
	- all stopped containers
	- all networks not used by at least one container
	- all dangling images
	- all dangling build cache
Are you sure you want to continue? [y/N] y
Total reclaimed space: 0B
</pre>

<p>Prune all containers, pods, and networks that are not in use.</p>

<pre>$ podman system prune --all
WARNING! This command removes:
	- all stopped containers
	- all networks not used by at least one container
	- all images without at least one container associated with them
	- all build cache
Are you sure you want to continue? [y/N] y
Deleted Images
ce21f047f73644dcb9cd55ad247433fb47ade48ad4f4e676881fbcb2d5735c76
c874afc1f445044eaa821da0c32328707406e546a688d8c4c22587a5f88a1992
2fce09cfad57c6de112654eeb6f6da1851f3ced1cff7ac0002378642c2c7ca84
0cd6d2e072175191823999cd189f8d262ba5e460271095570d8cffb1d9072e9a
172bdaffe628cc7b7f8b7b6695438afc612a9833382f5968a06740a3804c3b64
bf07fec943ec23054f3b81c0e65926a1c83dc82c50933dc6372c60e09fdb2d4f
b2f735cbb571dd6a28e66455af0623ecc81f9c5b74259d3e04b3bac3b178e965
cea2ff433c610f5363017404ce989632e12b953114fefc6f597a58e813c15d61
Deleted Networks
podman-default-kube-network
Total reclaimed space: 3.372GB
</pre>

<p>Prune all containers, build containers, pods, networks and dangling images.</p>

<pre>$ podman system prune --build
WARNING! This command removes:
	- all stopped containers
	- all networks not used by at least one container
	- all build containers
	- all dangling images
	- all dangling build cache
Are you sure you want to continue? [y/N] y
Deleted Containers
a8bfed41990114767c933d27bf5508b01cdc0f641dc36037b349648347c6ea64
Deleted Images
055733a33e7a78efa27d3c682df97a9e0489133bef071745144c8d0edda2d708
Total reclaimed space: 1.4GB
</pre>

<p>Prune containers by label.</p>

<pre>$ podman system prune --filter label=role=cleanup
WARNING! This command removes:
        - all stopped containers
        - all networks not used by at least one container
        - all dangling images
        - all dangling build cache
Are you sure you want to continue? [y/N] y
Deleted Containers
5cd96fb787274db888f8b587c3690be1edea25b7f66b030037c528e2cea10b34
Total reclaimed space: 24.55kB
</pre>

<p>Prune containers filter until. $ podman system prune --filter until=2m WARNING! This command removes: <br/> - all stopped containers <br/> - all networks not used by at least one container <br/> - all dangling images <br/> - all dangling build cache</p>

<p>Are you sure you want to continue? [y/N] y Deleted Containers a12f9f6f2d901bc145c1e2c27dc8e5e2d04050854f4d9e01a6e10b1019e2d345 0d08f2e467cbff04b63ccd83efeb6ccc6161f54c27d5100d1194defe7ea73cf7 815dc403e1bc85bfa4a9d3184cbbe77fd019ea66780bf0b42e8726d5956d9bd3 Total reclaimed space: 74.14kB</p>

<pre>With `--force` flag
</pre>

<p>$ podman system prune --force Total reclaimed space: 0B ```</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b></p>
 <h2>HISTORY</h2>
<p>February 2019, Originally compiled by Dan Walsh (dwalsh at redhat dot com) December 2020, converted filter information from docs.docker.com documentation by Dan Walsh (dwalsh at redhat dot com)</p>
