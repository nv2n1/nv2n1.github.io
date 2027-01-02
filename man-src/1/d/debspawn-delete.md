---
title: "debspawn-delete(1)"
name: "debspawn-delete"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debspawn-delete/"
description: "debspawn-delete – Remove a container image"
---

<p>debspawn-delete – Remove a container image</p> <h2>SYNOPSIS</h2>
<pre><code>debspawn delete [-h|--help] [--variant] [-a|--arch] [--suite] {NAME}</code></pre><h2>DESCRIPTION</h2>
<p>Remove an image known to <b>debspawn</b> and clear all data related to it. This explicitly includes any cached data, but does not include generated build artifacts that may still exist in the results directory.</p> <h2>OPTIONS</h2>
<p>NAME</p>
<p>The name of the container image to delete (usually a distribution suite name).</p>
<p>-h|--help</p>
<p>Print brief help information about available commands.</p>
<p>--variant</p>
<p>Set the variant of the selected image, that was used for bootstrapping.</p>
<p>-a|--arch</p>
<p>The architecture of the base image that should be selected.</p>
<p>--suite</p>
<p>Explicitly set a suite name (instead of having it derived from the container name).</p> <h2>SEE ALSO</h2>
<p>debspawn-create(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthias Klumpp &lt;mak@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2022 Matthias Klumpp</p>
