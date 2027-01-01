---
title: "lfs-getsom(1)"
name: "lfs-getsom"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-getsom/"
description: "lfs-getsom – list file attributes that are stored on an MDS"
---

<p>lfs-getsom – list file attributes that are stored on an MDS</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs getsom</code></td> <td>[<b>-h</b>] [<b>-s</b>|<b>-b</b>|<b>-f</b>] <i>FILE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command lists file attributes that are stored on the MDS. It is called with the full path and file name for a file on the Lustre file system. If no flags are used, then all file attributes stored on the MDS will be shown.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>-s</b></dt> 
<dd>Only show the size value of the SOM data for a given file.</dd> 
<dt><b>-b</b></dt> 
<dd>Only show the blocks value of the SOM data for a given file.</dd> 
<dt><b>-f</b></dt> 
<dd>Only show the flag value of the SOM data for a given file. Valid flags are: <pre>0 - Unknown or no SoM data, must get size from OSTs.
1 - Known strictly correct, FLR or DoM file (SoM guaranteed).
2 - Known stale - was right at some point in the past, but it is known (or likely) to be incorrect now (e.g. opened for write).
4 - Approximate, may never have been strictly correct, need to sync SOM data to achieve eventual consistency.
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>The <b>lfs getsom</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.12.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>llsom_sync</b>(8)</p>
