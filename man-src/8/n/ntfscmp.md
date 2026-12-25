---
title: "ntfscmp(8)"
name: "ntfscmp"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfscmp/"
description: "ntfscmp – compare two NTFS filesystems and tell the differences"
---

<p>ntfscmp – compare two NTFS filesystems and tell the differences</p> <h2>SYNOPSIS</h2>
<pre><code>ntfscmp [OPTIONS] DEVICE1 DEVICE2</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ntfscmp</b> program makes a comparison between two NTFS filesystems from all aspects and reports all variances it finds. The filesystems can be on block devices or images files. Ntfscmp can be used for volume verification however its primary purpose was to be an efficient development tool, used to quickly locate, identify and check the correctness of the metadata changes made to NTFS.</p>
<p>If one is interested only in the NTFS metadata changes then it could be useful to compare the metadata images created by using the --metadata option of <b><a href="/docs/linux/man/8-ntfsclone/">ntfsclone</a></b>(8) to eliminate the usually uninteresting timestamp changes.</p>
<p>The terse output of <b>ntfscmp</b> is intentional because the provided information is enough in each case to determine the exact differences. This can be achieved, for instance, if one compares the verbose outputs of <b><a href="/docs/linux/man/8-ntfsinfo/">ntfsinfo</a></b>(8) for each reported inodes by the <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) utility.</p> <h2>OPTIONS</h2>
<p>Below is a summary of the options that <b>ntfscmp</b> accepts.</p>
<dl> 
<dt><b>-P</b>, <b>--no-progress-bar</b></dt> 
<dd>Don't show progress bars.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>More informational output.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit.</dd>
</dl> <h2>EXIT CODES</h2>
<p>The exit code is 0 on success, non-zero otherwise.</p> <h2>KNOWN ISSUES</h2>
<p>No problem is known. If you would find otherwise then please send your report to the development team: ntfs-3g-devel@lists.sf.net</p> <h2>AUTHOR</h2>
<p><b>ntfscmp</b> was written by Szabolcs Szakacsits. It was ported to ntfs-3g by Erik Larsson.</p> <h2>AVAILABILITY</h2>
<p><b>ntfscmp</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g/wiki/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ntfsinfo/">ntfsinfo</a></b>(8), <b><a href="/docs/linux/man/8-ntfscat/">ntfscat</a></b>(8), <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/8-ntfsclone/">ntfsclone</a></b>(8), <b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
