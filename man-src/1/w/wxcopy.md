---
title: "wxcopy(1)"
name: "wxcopy"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wxcopy/"
description: "wxcopy – copy stdin or file into X11 cutbuffer"
---

<p>wxcopy – copy stdin or file into X11 cutbuffer</p> <h2>SYNOPSIS</h2>
<pre><code>wxcopy [options] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>wxcopy</b> copies stdin or <i>filename</i> into the cutbuffer. If no cutbuffer is specified, the data will be copied into cutbuffer 0 and the other cutbuffers will be rotated, if present. If a cutbuffer is specified, the data is copied into that cutbuffer, and no rotation of buffers is performed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--clear-selection</b></dt> 
<dd>Clears the PRIMARY selection owner. In practice it means that when you try to paste the data with the middle mouse button (for example) it will paste the data from cut buffer 0, instead of any eventually existing mouse selection.</dd> 
<dt><b>--cutbuffer</b><i> number</i></dt> 
<dd>Specifies the number of the cutbuffer to copy data to.</dd> 
<dt><b>-display</b> display-name</dt> 
<dd>The data will be copied in the cutbuffers of the specified display/screen.</dd> 
<dt><b>--help</b></dt> 
<dd>print a help message with the list of options.</dd> 
<dt><b>--no-limit</b></dt> 
<dd>Makes the normal 64kb limit check not to be performed, making the buffer attempt to grow to whatever size is required.</dd> 
<dt><b>--version</b></dt> 
<dd>print the version of Window Maker from which the program comes.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>wxpaste</b>(1), <b>wmaker</b>(1)</p> <h2>AUTHOR</h2>
<p>This man page was written by Marcelo Magallon &lt;mmagallo@debian.org&gt;.</p>
<p>Window Maker was written by Alfredo K. Kojima &lt;kojima@windowmaker.info&gt;.</p>
<p>Binary data compatibility and --no-limit stuff by Luke Kendall &lt;luke@research.canon.com.au&gt;.</p>
