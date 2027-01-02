---
title: "fs_getcacheparms(1)"
name: "fs_getcacheparms"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_getcacheparms/"
description: "fs_getcacheparms – Displays the current size and usage of the cache"
---

<p>fs_getcacheparms – Displays the current size and usage of the cache</p> <h2>SYNOPSIS</h2>
<p>fs getcacheparms [-help] [-files] [-excessive]</p><p>fs getca [-h] [-files] [-excessive]</p><h2>DESCRIPTION</h2>
<p>The <b>fs getcacheparms</b> command displays the current size of the cache (which can be in memory or on disk), and the amount currently in use.</p>
<p>The reported statistics are from kernel memory, so the reported size can differ from the setting specified in the <i>/etc/openafs/cacheinfo</i> file on a machine using a disk cache, if the <b>fs setcachesize</b> command has been used to alter cache size.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd> 
<dt><b>-files</b></dt> 
<dd>Displays the current number of cache files in use, and the maximum available, as well as displaying the current cache size.</dd> 
<dt><b>-excessive</b></dt> 
<dd>Displays detailed cache statistics, including the flags set on each cache element, and the distribution of cache entries by size.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output reports</p>

<pre>   AFS using &lt;amount&gt; of the cache's available &lt;size&gt; 1K byte blocks.
</pre>
<p>where &lt;amount&gt; is the number of kilobyte blocks currently used to cache data and status information, and &lt;size&gt; is the total current cache size.</p> <h2>EXAMPLES</h2>
<p>The following example shows the output on a machine with a 25000 kilobyte cache.</p>

<pre>   % fs getcacheparms
   AFS using 22876 of the cache's available 25000 1K byte blocks.
</pre>
<p>The following shows the output when asked to show file information.</p>

<pre>   % fs getcacheparm -files
   AFS using     0% of cache blocks (897 of 200000 1k blocks)
                 1% of the cache files (79 of 6250 files)
</pre>
<p>And finally, the following detailed information can be obtained by using the excessive flag</p>

<pre>   % fs getcacheparm -excessive
   AFS using     0% of cache blocks (897 of 200000 1k blocks)
                 1% of the cache files (79 of 6250 files)
           afs_cacheFiles:       6250
           IFFree:               6171
           IFEverUsed:             79
           IFDataMod:               0
           IFDirtyPages:            0
           IFAnyPages:              0
           IFDiscarded:             1
           DCentries:        3122
            0k-   4K:         74
            4k-  16k:       3045
           16k-  64k:          2
           64k- 256k:          0
          256k-   1M:          1
                &gt;=1M:          0
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fs_setcachesize</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
