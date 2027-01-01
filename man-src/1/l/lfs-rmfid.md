---
title: "lfs-rmfid(1)"
name: "lfs-rmfid"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-rmfid/"
description: "lfs-rmfid – remove file by FID"
---

<p>lfs-rmfid – remove file by FID</p> <h2>SYNOPSIS</h2>
<pre><code>lfs rmfid &lt;directory&gt; &lt;FID1&gt; [&lt;FID2&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This command removes file(s) specified by the <i>FID</i>. <br/> In some cases it is more optimal to remove files by their FIDs. The <b>directory</b> specifies a mountpoint of Lustre filesystem where given <b>FIDs</b> are stored. The mountpoint should be mounted with <b>user_fid2path</b> mount option and the caller has to have a right to modify the given files. rmfid will be trying to remove all hardlinks of the given file. FIDs can be wrapped with square brackets.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>lfs rmfid /mnt/lustre [0x200000400:0x1:0x0] [0x200000402:0x20:0x0]</b></dt> 
<dd>Remove files with FIDs [0x200000400:0x1:0x0] [0x200000402:0x20:0x0]</dd>
</dl> <h2>AUTHOR</h2>
<p>The <b>lfs rmfid</b> command is part of the Lustre filesystem.</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-path2fid</b>(1), <b>lfs-fid2path</b>(1)</p>
