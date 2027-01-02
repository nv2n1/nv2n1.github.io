---
title: "bladeRF-install-firmware(1)"
name: "bladerf-install-firmware"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bladerf-install-firmware/"
description: "bladeRF-install-firmware – BladeRF Firmware Utility"
---

<p>bladeRF-install-firmware – BladeRF Firmware Utility</p> <h2>SYNOPSIS</h2>
<pre><code>bladeRF-install-firmware [-h] [show help] [-i imagedir] [image_directory] [-f fpgaimage] [fpkg_image_file] [-u usbimage] [fx3_image_file]</code></pre><h2>OPTIONS</h2>
<p>This program works best without any arguments. If you already have the firmware tarball and are wanting to install it on a system without Internet access, then you can run this script with that file as an argument.</p> <h2>DESCRIPTION</h2>
<p>The FPGA image is built using non-free software and is not distributed by Debian. This program makes it easier for the end user to get recommended images from Nuand.com.</p>
<p>The bladeRF-cli application is used to load the FX3 firmware and the FPGA firmware.</p>
<p>The FX3 firmware only needs to be loaded once: it is stored in flash, and survives power cycling. The FPGA image needs to be loaded every time.</p>
<p>Recommended firmware and FPGA images to use: FX3 Image: https://nuand.com/fx3/latest.img FPGA: https://nuand.com/fpga</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 A. Maitland Bottoms &lt;bottoms@debian.org&gt;</p>
<p> <br/> Permission is hereby granted, free of charge, to any person obtaining a copy <br/> of this software and associated documentation files (the &quot;Software&quot;), to deal <br/> in the Software without restriction, including without limitation the rights <br/> to use, copy, modify, merge, publish, distribute, sublicense, and/or sell <br/> copies of the Software, and to permit persons to whom the Software is <br/> furnished to do so, subject to the following conditions:</p>
<p> <br/> The above copyright notice and this permission notice shall be included in <br/> all copies or substantial portions of the Software.</p>
<p> <br/> THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR <br/> IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, <br/> FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE <br/> AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER <br/> LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, <br/> OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN <br/> THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>bladeRF-cli(1)</p>
