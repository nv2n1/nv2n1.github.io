---
title: "dracut-catimages(8)"
name: "dracut-catimages"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dracut-catimages/"
description: "dracut-catimages – creates initial ramdisk image by concatenating images"
---

<p>dracut-catimages – creates initial ramdisk image by concatenating images</p> <h2>SYNOPSIS</h2>
<pre><code>dracut-catimages [OPTION...] &lt;initramfs base
    image&gt; [&lt;image&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>dracut-catimages creates an initial ramdisk image by concatenating several images from the command line and /var/lib/dracut/images/*.img</p> <h2>OPTIONS</h2>
<p><b>-f, --force</b></p>
<p>overwrite existing initramfs file.</p>
<p><b>-i, --imagedir</b></p>
<p>Directory with additional images to add (default: /var/lib/dracut/images/)</p>
<p><b>-o, --overlaydir</b></p>
<p>Overlay directory, which contains additional files that will be used to create an additional image</p>
<p><b>--nooverlay</b></p>
<p>Do not use the overlay directory</p>
<p><b>--noimagedir</b></p>
<p>Do not use the additional image directory</p>
<p><b>-h, --help</b></p>
<p>display help text and exit.</p>
<p><b>--debug</b></p>
<p>output debug information of the build process</p>
<p><b>-v, --verbose</b></p>
<p>verbose output during the build process</p> <h2>FILES</h2>
<p><i>/var/lib/dracut/images/*.img</i></p>
<p>images to work with</p> <h2>AUTHORS</h2>
<p>Harald Hoyer</p> <h2>AVAILABILITY</h2>
<p>The dracut-catimages command is part of the dracut package and is available from <i></i> &lt;https://github.com/dracut-ng/dracut&gt; <i>&quot;&quot;</i> &lt;&quot;https://github.com/dracut-ng/dracut&quot;&gt;</p> <h2>SEE ALSO</h2>
<p>man:dracut[8]</p>
