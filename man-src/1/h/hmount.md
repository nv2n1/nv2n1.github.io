---
title: "hmount(1)"
name: "hmount"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmount/"
description: "hmount – introduce a new HFS volume and make it current"
---

<p>hmount – introduce a new HFS volume and make it current</p> <h2>SYNOPSIS</h2>
<pre><code>hmount source-path [partition-no]</code></pre><h2>DESCRIPTION</h2>
<p><b>hmount</b> is used to introduce a new HFS volume. A UNIX pathname to the volume's source must be specified. The source may be a block device or a regular file containing an HFS volume image.</p>
<p>If the source medium is partitioned, one partition must be selected to be mounted. If there is only one HFS partition on the medium, it will be selected by default. Otherwise, the desired partition number must be specified (as the ordinal <i>n</i>th HFS partition) on the command-line. Partition number <b>0</b> can be specified to refer to the entire medium, ignoring what might otherwise be perceived as a partition map, although in practice this is probably only useful if you want this command to fail when the medium is partitioned.</p>
<p>The mounted volume becomes &quot;current&quot; so subsequent commands will refer to it. The current working directory for the volume is set to the root of the volume. This information is kept in a file named <i>.hcwd</i> in the user's home directory.</p>
<p>If the source medium is changed (e.g. floppy or CD-ROM disc exchanged) after <b>hmount</b> has been called, subsequent HFS commands will fail until the original medium is replaced or a different volume is made current. To use the same source path with the different medium, reissue the <b>hmount</b> command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>% hmount /dev/fd0</dt> 
<dd>If a Macintosh floppy disk is available as <b>/dev/fd0</b>, this command makes the floppy current for other HFS commands such as hls(1), hcd(1), hcopy(1), etc.</dd> 
<dt>% hmount /dev/sd2 1</dt> 
<dd>If a SCSI disk is available as <b>/dev/sd2</b>, this command finds the first HFS partition on the medium and makes it available for other HFS operations.</dd>
</dl> <h2>NOTES</h2>
<p><b>hmount</b> does not actually mount an HFS partition over a UNIX directory in the traditional <a href="/docs/linux/man/8-mount/">mount</a>(8) sense. It is merely a &quot;virtual&quot; mount, as a point of convenience for future HFS operations. Each HFS command independently opens, operates on, and closes the named source path given to <b>hmount</b>.</p> <h2>SEE ALSO</h2>
<p>hfsutils(1), hformat(1), humount(1), hvol(1)</p> <h2>FILES</h2>
<p>$HOME/.hcwd</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
