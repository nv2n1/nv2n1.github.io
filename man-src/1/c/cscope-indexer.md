---
title: "cscope-indexer(1)"
name: "cscope-indexer"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cscope-indexer/"
description: "cscope-indexer – Script to index files for cscope"
---

<p>cscope-indexer – Script to index files for cscope</p>
 <h2>SYNOPSIS</h2>
<pre><code>cscope-indexer [-v] [-f database_file] [-i
    list_file] [-l] [-r]</code></pre><h2>DESCRIPTION</h2>
<p>This script generates a list of files to index (cscope.out), which is then (optionally) used to generate a cscope database. You can use this script to just build a list of files, or it can be used to build a list and database. This script is not used to just build a database (skipping the list of files step), as this can be simply done by just calling &quot;cscope -b&quot;.</p>
<p>Normally, cscope will do its own indexing, but this script can be used to force indexing. This is useful if you need to recurse into subdirectories, or have many files to index (you can run this script from a cron job, during the night). It is especially useful for large projects, which can contstantly have source files added and deleted; by using this script, the changing sources files are automatically handled.</p>
<p>Currently, any paths containing &quot;/CVS/&quot; or &quot;/RCS/&quot; are stripped out (ignored).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f database_file</b></dt> 
<dd>Specifies the cscope database file (default: cscope.out).  </dd> 
<dt><b>-i list_file</b></dt> 
<dd>Specifies the name of the file into which the list of files to index is placed (default: cscope.files).  </dd> 
<dt><b>-l</b></dt> 
<dd>Suppress the generation/updating of the cscope database file. Only a list of files is generated.  </dd> 
<dt><b>-r</b></dt> 
<dd>Recurse into subdirectories to locate files to index. Without this option, only the current directory is searched.  </dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose. Output simple progress messages.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cscope/">cscope</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written for the Debian GNU/Linux system by Robert Lemmen &lt;robertle@semistable.com&gt; (but may be used by others, of course)</p>
