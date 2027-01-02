---
title: "dexqv(1)"
name: "dexqv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dexqv/"
description: "dexqv – compress a set of .quiva files"
---

<p>dexqv – compress a set of .quiva files</p> <h2>SYNOPSIS</h2>
<pre><code>dexqv [-vkl] &lt;path:quiva&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Dexqv compresses a set of .quiva files into new files with a .dexqv extension. That is, submitting G.quiva will result in a compressed image G.dexqv, and G.quiva will not longer exist.</p>
<p>The -k flag prevents the removal of G.quiva. With -v set progress is reported, otherwise the command runs silently. If slightly more compression is desired at the expense of being a bit &quot;lossy&quot; then set the -l option. This option is experimental in that it remains to be seen if Quiver gives the same results with the scaled values responsible for the loss. Undexqv reverses the compression of dexqv, replacing the uncompressed image of G.dexqv with G.quiva. The flags are analgous to the v &amp; k flags for dexqv. The compression factor is typically 3.4 or so (4.0 or so with -l set).</p>
<p>By .fastq convention each QV vector is output by undexqv as a line without intervening new-lines, and by default the Deletion Tag vector is in lower case letters. The -U option specifies upper case letters should instead be used for said vector.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>dexqv:</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>dexqv</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info dexqv</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
