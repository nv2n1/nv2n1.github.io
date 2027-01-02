---
title: "nsaconv(6)"
name: "nsaconv"
section: "6"
letter: "n"
url: "/docs/linux/man/6-nsaconv/"
description: "nsaconv – NSA archive converter"
---

<p>nsaconv – NSA archive converter</p> <h2>SYNOPSIS</h2>
<pre><code>nsaconv [-e] [-j] [-ns2] [-ns3] [-q quality] src_width dst_width src_archive_file dst_archive_file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>nsaconv</b> command.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>

<p><b>nsaconv</b> is a program that converts the archive file of the visual novel games engine ONScripter into different width or quality. It is useful to adjust the size of the archive file. And it is also useful to adjust the width of the game for playing on some hand-held game platform like PSP.</p>

<p>The src_width should be 640 or 800. And the dst_width can be 176, 220, 320, 360, 384, 640, and etc.</p> <h2>OPTIONS</h2>
<dl> 
<dt> <b>-e</b> </dt> 
<dd>Enhanced mode.</dd> 
<dt> <b>-j</b> </dt> 
<dd>Convert BMPs to JPGs.</dd> 
<dt> <b>-ns2</b> </dt> 
<dd>The archive type is NS2.</dd> 
<dt> <b>-ns3</b> </dt> 
<dd>The archive type is NS3.</dd> 
<dt> <b>-q </b><i>quality</i><i> </i></dt> 
<dd>Adjust JPEG quality, from 0 to 100.</dd>
</dl> <h2>SEE ALSO</h2>
<p>onscripter (6), nsadec (6), sardec (6).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ying-Chun Liu (PaulLiu) grandpaul@gmail.com for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
