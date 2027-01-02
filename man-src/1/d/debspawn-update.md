---
title: "debspawn-update(1)"
name: "debspawn-update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debspawn-update/"
description: "debspawn-update – Update a container image"
---

<p>debspawn-update – Update a container image</p> <h2>SYNOPSIS</h2>
<pre><code>debspawn update [-h|--help] [--variant] [-a|--arch] [--suite] [--recreate] {NAME}</code></pre><h2>DESCRIPTION</h2>
<p>Update a container base image. This achieves the same thing as running <b>apt update &amp;&amp; apt full-upgrade</b> on the base image and making the changes permanent. Additionally, <b>debspawn update</b> will prune all caches and ensure all required packages and scripts are installed in the container image.</p>
<p>Running <b>debspawn update</b> on the images that are in use about once a week ensures builds will happen faster, due to less changes that have to be done prior to each build.</p> <h2>EXAMPLES</h2>
<p>Updating images is easy, you just pass the same arguments you used for creating them, but use the <b>update</b> subcommand instead:</p>
 <pre>			$ <b>debspawn update</b> sid
			$ <b>debspawn update</b> --arch=i386 cosmic
		</pre> <h2>OPTIONS</h2>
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
<p>--recreate</p>
<p>Re-create the container image from scratch using the settings used to create it previously, instead of just updating it.</p> <h2>SEE ALSO</h2>
<p>debspawn-create(1), debspawn-build(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthias Klumpp &lt;mak@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2022 Matthias Klumpp</p>
