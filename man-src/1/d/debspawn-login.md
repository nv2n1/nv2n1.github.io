---
title: "debspawn-login(1)"
name: "debspawn-login"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debspawn-login/"
description: "debspawn-login – Open interactive shell session in a container"
---

<p>debspawn-login – Open interactive shell session in a container</p> <h2>SYNOPSIS</h2>
<pre><code>debspawn login [-h|--help] [--variant] [-a|--arch] [--suite] [--persistent] [--allow] [--boot] {NAME}</code></pre><h2>DESCRIPTION</h2>
<p>This command enters an interactive shell session in a container that is normally used for building. This can be useful to inspect the build environment, or to manually customize the container image for special applications if the <b>--persistent</b> flag is set.</p> <h2>OPTIONS</h2>
<p>NAME</p>
<p>The name of the container image (usually a distribution suite name).</p>
<p>-h|--help</p>
<p>Print brief help information about available commands.</p>
<p>--variant</p>
<p>Set the variant of the selected image, that was used for bootstrapping.</p>
<p>-a|--arch</p>
<p>The architecture of the base image that should be selected.</p>
<p>--suite</p>
<p>Explicitly set a suite name (instead of having it derived from the container name).</p>
<p>--persistent</p>
<p>Make changes done in the session persistent.</p>
<p>--allow</p>
<p>List one or more additional permissions to grant the container. Takes a comma-separated list of capability names.</p>
<p>--boot</p>
<p>Boot container image (requires the image to contain an init system).</p> <h2>SEE ALSO</h2>
<p>debspawn(1), <a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthias Klumpp &lt;mak@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2022 Matthias Klumpp</p>
