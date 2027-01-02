---
title: "sqfsdiff(1)"
name: "sqfsdiff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqfsdiff/"
description: "sqfsdiff – compare two squashfs images by contents and metadata"
---

<p>sqfsdiff – compare two squashfs images by contents and metadata</p> <h2>SYNOPSIS</h2>
<pre><code>sqfsdiff [OPTIONS...] --old &lt;first&gt; --new &lt;second&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Compare two squashfs images. In contrast to doing a direct diff of the images, this actually parses the filesystems and generates a more meaningful difference report.</p>
<p>If only contents are compared, any differences in packed file layout, ordering, compression, inode meta data and so on is ignored and the two images are considered equal if each directory contains the same entries, symlink with the same paths have the same targets, device nodes the same device number and files the same size and contents.</p>
<p>A report of any difference is printed to stdout. The exit status is similar that of <a href="/docs/linux/man/1-diff/">diff</a>(1): 0 means equal, 1 means different, 2 means problem.</p>
<p>Possible options:</p>
<dl> 
<dt><b>--old</b>, <b>-a</b> &lt;first&gt;</dt> 
<dd>Specify the first filesystem image or source directory, relativ to which the changes are evaluated.</dd> 
<dt><b>--new</b>, <b>-b</b> &lt;second&gt;</dt> 
<dd>Specify the second filesystem image to source directory to compare to the first one.</dd> 
<dt><b>--no-contents</b>, <b>-C</b></dt> 
<dd>Do not compare file contents.</dd> 
<dt><b>--no-owner</b>, <b>-O</b></dt> 
<dd>Do not compare file owners.</dd> 
<dt><b>--no-permissions</b>, <b>-P</b></dt> 
<dd>Do not compare permission bits.</dd> 
<dt><b>--timestamps</b>, <b>-T</b></dt> 
<dd>Compare file timestamps.</dd> 
<dt><b>--inode-num</b>, <b>-I</b></dt> 
<dd>Compare inode numbers of all files.</dd> 
<dt><b>--super</b>, <b>-S</b></dt> 
<dd>Also compare meta data in super blocks.</dd> 
<dt><b>--extract</b>, <b>-e</b> &lt;path&gt;</dt> 
<dd>Extract files that exist in both images but have different contents to the specified directory. Contents of the first image end up in a sub directory named <b>old</b> and the contents of the second image in a sub directory named <b>new</b>.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print help text and exit.</dd> 
<dt><b>--version</b>, <b>-V</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is similar that of <a href="/docs/linux/man/1-diff/">diff</a>(1): 0 means equal, 1 means different, 2 means problem.</p> <h2>SEE ALSO</h2>
<p>rdsquashfs(1), sqfs2tar(1)</p> <h2>AUTHOR</h2>
<p>Written by David Oberhollenzer.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019 David Oberhollenzer et al License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
