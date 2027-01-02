---
title: "ptrepack(1)"
name: "ptrepack"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptrepack/"
description: "ptrepack – Copy any PyTables Leaf, Group or complete subtree into another file."
---

<p>ptrepack – Copy any PyTables Leaf, Group or complete subtree into another file.</p> <h2>SYNOPSIS</h2>
<pre><code>ptrepack -h -v -o -R start,stop,step --non-recursive --dest-title=title --dont-copyuser-attrs --overwrite-nodes --complevel=(0-9) --complib=lib --shuffle=(0|1) --fletcher32=(0|1) --keep-source-filters --upgrade-flavors --dont-regenerate-old-indexes sourcefile:sourcegroup destfile:destgroup</code></pre><h2>DESCRIPTION</h2>
<p>Copy any Leaf, Group or complete subtree from a PyTables file into another file.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Prints a help text.</dd> 
<dt><b>-v</b></dt> 
<dd>Show more information.</dd> 
<dt><b>-o</b></dt> 
<dd>Overwrite destination file.</dd> 
<dt><b>-R RANGE</b></dt> 
<dd>Select a RANGE of rows in the form <i>start,stop,step</i> during the copy of <i>all</i> the leaves.</dd> 
<dt><b>--non-recursive</b></dt> 
<dd>Do not do a recursive copy. Default is to do it.</dd> 
<dt><b>--dest-title=title</b></dt> 
<dd>Title for the new file (if not specified, the source is copied).</dd> 
<dt><b>--dont-copy-userattrs</b></dt> 
<dd>Do not copy the user attrs (default is to do it).</dd> 
<dt><b>--overwrite-nodes</b></dt> 
<dd>Overwrite destination nodes if they exist. Default is not to overwrite them.</dd> 
<dt><b>--complevel=(0-9)</b></dt> 
<dd>Set a compression level (0 for no compression, which is the default).</dd> 
<dt><b>--complib=lib</b></dt> 
<dd>Set the compression library to be used during the copy. <i>lib</i> can be set to &quot;zlib&quot;, &quot;lzo&quot;, &quot;ucl&quot; or &quot;bzip2&quot;. Defaults to &quot;zlib&quot;.</dd> 
<dt><b>--shuffle=(0|1)</b></dt> 
<dd>Activate or not the shuffling filter (default is active if complevel&gt;0).</dd> 
<dt><b>--fletcher32=(0|1)</b></dt> 
<dd>Whether to activate or not the fletcher32 filter (not active by default).</dd> 
<dt><b>--keep-source-filters</b></dt> 
<dd>Use the original filters in source files. The default is not doing that if any of --complevel, --complib, --shuffle or --fletcher32 option is specified.</dd> 
<dt><b>--upgrade-flavors</b></dt> 
<dd>When repacking PyTables 1.x files, the flavor of leaves will be unset. With this, such a leaves will be serialized as objects with the internal flavor (&quot;numpy&quot; for 2.x series).</dd> 
<dt><b>--dont-regenerate-old-indexes</b></dt> 
<dd>Disable regenerating old indexes. The default is to regenerate old indexes as they are found.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ptdump</b>(1). <br/> These utilities are documented fully by <i>PyTables user's manual</i>.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Francesc Altet &lt;faltet@carabos.com&gt;.</p>
