---
title: "sarconv(6)"
name: "sarconv"
section: "6"
letter: "s"
url: "/docs/linux/man/6-sarconv/"
description: "sarconv – program to convert SAR archive"
---

<p>sarconv – program to convert SAR archive</p> <h2>SYNOPSIS</h2>
<pre><code>sarconv [-j] [-q quality] {src_width} {dst_width} {src_archive_file} {dst_archive_file}</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sarconv</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>sarconv</b> is a program that converts the SAR archive file of the visual novel games engine ONScripter into different width or quality. It is useful to adjust the size of the archive file. And it is also useful to adjust the width of the game for playing on some hand-held game platform like PSP or iPod.</p>
<p>The src_width should be 640 or 800. And the dst_width can be 176, 220, 320, 360, 384, 640, and etc.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<p><b>-j</b></p>
<p>BMP files are converted to JPEG files while keeping the filenames unchanged.</p>
<p><b>-q </b><b></b><i>quality</i></p>
<p>Adjust JPEG quality, from 0 to 100.</p> <h2>SEE ALSO</h2>
<p><b>onscripter</b>(6), <b>sardec</b>(6), <b>nsaconv</b>(6)</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b> &lt;paulliu@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022 paulliu <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
