---
title: "systemd.mstack(7)"
name: "systemd-mstack"
section: "7"
letter: "s"
url: "/docs/linux/man/7-systemd-mstack/"
description: "systemd.mstack – Mount stacks in self descriptive directories"
---

<p>systemd.mstack – Mount stacks in self descriptive directories</p> <h2>DESCRIPTION</h2>
<p>Directories with the &quot;.mstack/&quot; suffix may encode 'mount stacks' for assembling OS mount hierarchies based on bind and overlay mounts, for use in <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1)'s <b>--mstack=</b> switch or the service manager's <b>RootMStack=</b> setting for services. &quot;.mstack/&quot; directories may contain various files and subdirectories, where each will effect one layer of an &quot;overlayfs&quot; mount, or a bind mount. The name of the file or subdirectory indicates how it shall be used in the mount hierarchy. Specifically, the following names are defined:</p>

<p>1.A layer@<i>id</i>/ directory will be turned into a layer of an overlayfs mount. The &quot;id&quot; identifier is used to define the order of the layers: a version sort is executed, with the first entry being the bottom layer in the &quot;overlayfs&quot; stack, and the last entry becoming the highest layer (precisely: highest &quot;lowerdir&quot;) in the &quot;overlayfs&quot; stack.</p>

<p>2.Similar, a layer@<i>id</i>.raw regular file will be mounted as a DDI, and the resulting mount will be turned into an overlayfs layer, following the same sorting rules.</p>

<p>3.An rw directory will be turned into a writable layer at the very top of the &quot;overlayfs&quot; stack. A subdirectory data of it will become the &quot;upperdir&quot;, a subdirectory work will become the &quot;workdir&quot;. Note that these two subdirectories do not need to be created explicitly, they are created automatically on first use should they be missing.</p>

<p>4.A bind@<i>location</i>/ directory will be bind mounted to the mount point indicated by the <i>location</i> identifier, in read-write fashion. The location is encoded via the same escaping logic used for naming &quot;.mount&quot; units, i.e. slashes become dashes.</p>

<p>5.Similar, a bind@<i>location</i>.raw file will be mounted as a DDI, and the resulting mount bind mounted to the specified location.</p>

<p>6.A robind@<i>location</i>/ is treated very similar to bind@<i>location</i>/, but the resulting bind mount is read-only.</p>

<p>7.Similar, robind@<i>location</i>.raw creates a read-only bind mount from a DDI.</p>

<p>8.If a root/ subdirectory exists, it is used as root of the resulting mount hierarchy, and only the usr/ subtree of the overlayfs mount will be bound to usr/ in the hierarchy.</p>
<p>Note that each of the entry types above may be a symbolic link pointing to a directory or image file, instead a directory or image file itself.</p>
<p>On each listed file or subdirectory type the <b><a href="/docs/linux/man/7-systemd-v/">systemd.v</a></b>(7) functionality may be used, for automatic selection of versioned resources.</p>
<p>Use the <b>systemd-mstack</b>(1) tool to process or mount .mstack/ directories from the command line.</p> <h2>EXAMPLES</h2>
<p>The following .mstack/ consists of two read-only overlayfs layers as DDI, plus one writable directory on top. The read-only layers are symlinked:</p>

<p>1.foobar.mstack/layer@0.raw → ../base.raw</p>

<p>2.foobar.mstack/layer@1.raw → ../app.raw</p>

<p>3.foobar.mstack/rw/</p>
<p>The following .mstack/ consists of a read-only DDI mounted to &quot;/usr/&quot; and writable root:</p>

<p>1.waldo.mstack/layer@0.raw → ../vendor.raw</p>

<p>2.waldo.mstack/root/</p>
<p>The following .mstack/ consists of a read-only DDI mounted as root, but a writable /var/ mounted on top:</p>

<p>1.quux.mstack/layer@0.raw → ../myapp1.raw</p>

<p>2.quux.mstack/bind:var → ../myapp1-var/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-mstack</b>(1), <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5), <b><a href="/docs/linux/man/7-systemd-v/">systemd.v</a></b>(7), <b><a href="/docs/linux/man/1-systemd-vpick/">systemd-vpick</a></b>(1)</p>
