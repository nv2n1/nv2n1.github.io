---
title: "decode(3)"
name: "decode"
section: "3"
letter: "d"
url: "/docs/linux/man/3-decode/"
description: "zipfile::decode – Access to zip archives"
---

<p>zipfile::decode – Access to zip archives</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require fileutil::decode 0.2.1</p><p>package require Trf</p><p>package require zlibtcl</p><p>package require zipfile::decode ?0.10.1?</p><p>::zipfile::decode::archive</p><p>::zipfile::decode::close</p><p>::zipfile::decode::comment adict</p><p>::zipfile::decode::content archive</p><p>::zipfile::decode::copyfile adict path dst</p><p>::zipfile::decode::files adict</p><p>::zipfile::decode::getfile zdict path</p><p>::zipfile::decode::hasfile adict path</p><p>::zipfile::decode::filesize zdict path</p><p>::zipfile::decode::filecomment zdict path</p><p>::zipfile::decode::iszip archive</p><p>::zipfile::decode::open archive</p><p>::zipfile::decode::unzip adict dstdir</p><p>::zipfile::decode::unzipfile archive dstdir</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Note: packages Trf and zlibtcl are not required if TCL 8.6 is available. This package provides commands to decompress and access the contents of zip archives.</p> <h2>API</h2>
<dl> 
<dt><b>::zipfile::decode::archive</b></dt> 
<dd>This command decodes the last opened (and not yet closed) zip archive file. The result of the command is a dictionary describing the contents of the archive. The structure of this dictionary is not public. Proper access should be made through the provided accessor commands of this package.</dd> 
<dt><b>::zipfile::decode::close</b></dt> 
<dd>This command releases all state associated with the last call of <b>::zipfile::decode::open</b>. The result of the command is the empty string.</dd> 
<dt><b>::zipfile::decode::comment</b> <i>adict</i></dt> 
<dd>This command takes a dictionary describing the currently open zip archive file, as returned by <b>::zipfile::decode::archive</b>, and returns the global comment of the archive.</dd> 
<dt><b>::zipfile::decode::content</b> <i>archive</i></dt> 
<dd>This is a convenience command which decodes the specified zip <i>archive</i> file and returns the list of paths found in it as its result.</dd> 
<dt><b>::zipfile::decode::copyfile</b> <i>adict</i> <i>path</i> <i>dst</i></dt> 
<dd>This command takes a dictionary describing the currently open zip archive file, as returned by <b>::zipfile::decode::archive</b>, and copies the decompressed contents of the file <i>path</i> in the archive to the the file <i>dst</i>. An error is thrown if the file is not found in the archive.</dd> 
<dt><b>::zipfile::decode::files</b> <i>adict</i></dt> 
<dd>This command takes a dictionary describing the currently open zip archive file, as returned by <b>::zipfile::decode::archive</b>, and returns the list of files found in the archive.</dd> 
<dt><b>::zipfile::decode::getfile</b> <i>zdict</i> <i>path</i></dt> 
<dd>This command takes a dictionary describing the currently open zip archive file, as returned by <b>::zipfile::decode::archive</b>, and returns the decompressed contents of the file <i>path</i> in the archive. An error is thrown if the file is not found in the archive.</dd> 
<dt><b>::zipfile::decode::hasfile</b> <i>adict</i> <i>path</i></dt> 
<dd>This command takes a dictionary describing the currently open zip archive file, as returned by <b>::zipfile::decode::archive</b>, and check if the specified <i>path</i> is found in the archive. The result of the command is a boolean flag, <b>true</b> if the path is found, and <b>false</b> otherwise.</dd> 
<dt><b>::zipfile::decode::filesize</b> <i>zdict</i> <i>path</i></dt> 
<dd>This command takes a dictionary describing the currently open zip archive file, as returned by <b>::zipfile::decode::archive</b>, and returns the decompressed size of the file <i>path</i> in the archive. An error is thrown if the file is not found in the archive.</dd> 
<dt><b>::zipfile::decode::filecomment</b> <i>zdict</i> <i>path</i></dt> 
<dd>This command takes a dictionary describing the currently open zip archive file, as returned by <b>::zipfile::decode::archive</b>, and returns the per-file comment of the file <i>path</i> in the archive. An error is thrown if the file is not found in the archive.</dd> 
<dt><b>::zipfile::decode::iszip</b> <i>archive</i></dt> 
<dd>This command takes the path of a presumed zip <i>archive</i> file and returns a boolean flag as the result of the command telling us if it actually is a zip archive (<b>true</b>), or not (<b>false</b>).</dd> 
<dt><b>::zipfile::decode::open</b> <i>archive</i></dt> 
<dd>This command takes the path of a zip <i>archive</i> file and prepares it for decoding. The result of the command is the empty string. All important information is stored in global state. If multiple open calls are made one after the other only the state of the last call is available to the other commands.</dd> 
<dt><b>::zipfile::decode::unzip</b> <i>adict</i> <i>dstdir</i></dt> 
<dd>This command takes a dictionary describing the currently open zip archive file, as returned by <b>::zipfile::decode::archive</b>, and unpacks the archive in the given destination directory <i>dstdir</i>. The result of the command is the empty string.</dd> 
<dt><b>::zipfile::decode::unzipfile</b> <i>archive</i> <i>dstdir</i></dt> 
<dd>This is a convenience command which unpacks the specified zip <i>archive</i> file in the given destination directory <i>dstdir</i>. <p>The result of the command is the empty string.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>zipfile</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>decompression, zip</p> <h2>CATEGORY</h2>
<p>File</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2008-2022 Andreas Kupries
</pre>
