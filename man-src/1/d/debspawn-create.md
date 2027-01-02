---
title: "debspawn-create(1)"
name: "debspawn-create"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debspawn-create/"
description: "debspawn-create – Create new container images"
---

<p>debspawn-create – Create new container images</p> <h2>SYNOPSIS</h2>
<pre><code>debspawn create [-h|--help] [--variant] [-a|--arch] [--suite] [--mirror] [--components] [--base-suite] [--extra-suites] [--extra-sourceslist-lines] [--allow-recommends] [--extra-packages] [--with-init] {NAME}</code></pre><h2>DESCRIPTION</h2>
<p>Create a new base image for a suite known to <b>debootstrap(1)</b> or <b>mmdebstrap(1)</b>. The image will later be used to spawn ephemeral containers in which packages can be built. If <b>mmdebstrap</b> is installed on the system it will be preferred over <b>debootstrap</b> unless a specific bootstrap tool is set in the global configuration.</p> <h2>EXAMPLES</h2>
<p>You can easily create images for any suite that has a script in <b>debootstrap</b>. For example, to create a Debian Unstable image for your current machine architecture, you can use:</p>
<p>$ <b>debspawn create</b> unstable</p>
<p>A more advanced example, for building on Ubuntu 18.10 on the x86 architecture:</p>
<p>$ <b>debspawn create</b> --arch=i386 cosmic</p>
<p>The suite name is inferred from the container image name given as positional parameter. If it can not be inferred, you will need to pass the <b>--suite</b> parameter with the primary suite name for this image. If a <b>--base-suite</b> is passed and no <b>--suite</b> is set, the image name will automatically be assumed to be for an overlay suite, which may not always be the desired result.</p> <h2>OPTIONS</h2>
<p>NAME</p>
<p>The name of the container image to create (usually the name of the suite).</p>
<p>-h|--help</p>
<p>Print brief help information about available commands.</p>
<p>--variant</p>
<p>Set the bootstrap script variant (use `none` to select no variant).</p>
<p>-a|--arch</p>
<p>The architecture of the container.</p>
<p>--suite</p>
<p>Explicitly set a suite name (instead of having it derived from the container name).</p>
<p>--mirror</p>
<p>Set a specific mirror to bootstrap from.</p>
<p>--components</p>
<p>A comma-separated list of archive components to enable in the newly created image.</p>
<p>--base-suite</p>
<p>A full suite that forms the base of the selected partial suite (e.g. for -updates and -backports).</p>
<p>--extra-suites</p>
<p>Space-separated list of additional suites that should also be added to the sources.list file.</p>
<p>--extra-sourceslist-lines</p>
<p>Lines that should be added to the build environments source.list verbatim. Separate lines by linebreaks.</p>
<p>--allow-recommends</p>
<p>Do not disable APT installing &quot;recommends&quot;-type dependencies by default, and instead use the default behavior for full, normal system installations with &quot;recommends&quot; enabled.</p>
<p>--extra-packages</p>
<p>A comma-separated list of additional packages to install into the image during bootstrap.</p>
<p>--with-init</p>
<p>Include an init system in this image, so it is bootable.</p> <h2>SEE ALSO</h2>
<p>debspawn-build(1), debootstrap(1), <a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthias Klumpp &lt;mak@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2022 Matthias Klumpp</p>
