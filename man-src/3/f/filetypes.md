---
title: "filetypes(3)"
name: "filetypes"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filetypes/"
description: "fileutil::magic::filetype – Procedures implementing file-type recognition"
---

<p>fileutil::magic::filetype – Procedures implementing file-type recognition</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require fileutil::magic::filetype ?2.0?</p><p>::fileutil::magic::filetype filename</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a command for the recognition of file types in pure Tcl.</p>
<p>The core part of the recognizer was generated from a &quot;<a href="/docs/linux/man/5-magic/">magic</a>(5)&quot; file containing the checks to perform to recognize files, and associated file-types.</p>
<p><i>Beware!</i> This recognizer is large, about 752 Kilobyte of generated Tcl code.</p>
<dl> 
<dt><b>::fileutil::magic::filetype</b> <i>filename</i></dt> 
<dd>This command is similar to the command <b>fileutil::fileType</b>. <p>Returns a list containing a list of descriptions, a list of mimetype components, and a list file extensions. Returns an empty string if the file content is not recognized.</p> </dd>
</dl> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i><a href="/docs/linux/man/1-file/">File</a>(1) sources</i> [ftp://ftp.astron.com/pub/file/] This site contains the current sources for the file command, including the magic definitions used by it. The latter were used by us to generate this recognizer.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>fileutil :: magic</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-file/">file</a>(1), fileutil, <a href="/docs/linux/man/5-magic/">magic</a>(5)</p> <h2>KEYWORDS</h2>
<p>file recognition, file type, file utilities, type</p> <h2>CATEGORY</h2>
<p>Programming tools</p>
