---

title: "lsinitrd(1)"
name: "lsinitrd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsinitrd/"
description: "lsinitrd – tool to show the contents of an initramfs image"
---

<p>lsinitrd – tool to show the contents of an initramfs image</p> <h2>SYNOPSIS</h2>
<p>lsinitrd ['OPTION...'] [&lt;image&gt; [&lt;filename&gt; [&lt;filename&gt; [...] ]]]</p><p>lsinitrd ['OPTION...'] -k &lt;kernel version&gt;</p><h2>DESCRIPTION</h2>
<p>lsinitrd shows the contents of an initramfs image. if &lt;image&gt; is omitted, then lsinitrd determines the default location based on the local configuration or Linux distribution policy.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>print a help message and exit.</p>
<p><b>-s, --size</b></p>
<p>sort the contents of the initramfs by size.</p>
<p><b>-f, --file</b> <i>&lt;filename&gt;</i></p>
<p>print the contents of &lt;filename&gt;.</p>
<p><b>-k, --kver</b> <i>&lt;kernel version&gt;</i></p>
<p>inspect the initramfs of &lt;kernel version&gt;.</p>
<p><b>-m, --mod</b></p>
<p>list dracut modules included of the initramfs image.</p>
<p><b>--unpack</b></p>
<p>unpack the initramfs to the current directory, instead of displaying the contents. If optional filenames are given, will only unpack specified files, else the whole image will be unpacked. Won’t unpack anything from early cpio part.</p>
<p><b>--unpackearly</b></p>
<p>unpack the early microcode initramfs to the current directory, instead of displaying the contents. Same as --unpack, but only unpack files from early cpio part.</p>
<p><b>-v, --verbose</b></p>
<p>unpack verbosely</p> <h2>AVAILABILITY</h2>
<p>The lsinitrd command is part of the dracut package and is available from <i></i> &lt;https://github.com/dracut-ng/dracut&gt; <i>&quot;&quot;</i> &lt;&quot;https://github.com/dracut-ng/dracut&quot;&gt;</p> <h2>AUTHORS</h2>
<p>Harald Hoyer</p>
<p>Amerigo Wang</p>
<p>Nikoli</p> <h2>SEE ALSO</h2>
<p>man:dracut[8]</p>
