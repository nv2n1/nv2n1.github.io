---
title: "ktImportDiskUsage(1)"
name: "ktimportdiskusage"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktimportdiskusage/"
description: "ktImportDiskUsage – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktImportDiskUsage – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<p>Creates a Krona chart of disk usage of files and folders in the specified directory. Symbolic links and mount points within the directory are not followed. Small files or folders (that are less than 0.1% of the total size) will be grouped. The chart can be colored by log[10] of the number of days since each file or folder was modified.</p>
<p>ktImportDiskUsage [options] &lt;dir&gt;</p>
<dl> 
<dt>[-o &lt;string&gt;]</dt> 
<dd>Output file name. [Default: 'du.krona.html']</dd> 
<dt>[-u &lt;string&gt;]</dt> 
<dd>URL of Krona resources to use instead of bundling them with the chart (e.g. &quot;http://krona.sourceforge.net&quot;). Reduces size of charts and allows updates, though charts will not work without access to this URL.</dd>
</dl>
