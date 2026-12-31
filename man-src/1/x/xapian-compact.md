---

title: "xapian-compact(1)"
name: "xapian-compact"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xapian-compact/"
description: "xapian-compact – Compact a database, or merge and compact several"
---

<p>xapian-compact – Compact a database, or merge and compact several</p> <h2>SYNOPSIS</h2>
<pre><code>xapian-compact [OPTIONS] SOURCE_DATABASE... DESTINATION_DATABASE</code></pre><h2>DESCRIPTION</h2>
<p>xapian-compact - Compact a database, or merge and compact several</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--blocksize</b>=<i>B</i></dt> 
<dd>Set the blocksize in bytes (e.g. 4096) or K (e.g. 4K) (must be between 2K and 64K and a power of 2, default 8K)</dd> 
<dt><b>-n</b>, <b>--no-full</b></dt> 
<dd>Disable full compaction</dd> 
<dt><b>-F</b>, <b>--fuller</b></dt> 
<dd>No effect for glass since Xapian 1.4.31</dd> 
<dt><b>-m</b>, <b>--multipass</b></dt> 
<dd>If merging more than 3 databases, merge the postlists in multiple passes (which is generally faster but requires more disk space for temporary files)</dd> 
<dt><b>--no-renumber</b></dt> 
<dd>Preserve the numbering of document ids (useful if you have external references to them, or have set them to match unique ids from an external source). Currently this option is only supported when merging databases if they have disjoint ranges of used document ids</dd> 
<dt><b>-s</b>, <b>--single-file</b></dt> 
<dd>Produce a single file database (not supported for chert)</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
