---
title: "cfront(3)"
name: "cfront"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cfront/"
description: "fileutil::magic::cfront – Generator core for compiler of magic(5) files"
---

<p>fileutil::magic::cfront – Generator core for compiler of <a href="/docs/linux/man/5-magic/">magic</a>(5) files</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require fileutil::magic::cfront ?1.3.2?</p><p>package require fileutil::magic::cgen ?1.2.0?</p><p>package require fileutil::magic::rt ?1.2.0?</p><p>package require struct::list</p><p>package require fileutil</p><p>::fileutil::magic::cfront::compile path...</p><p>::fileutil::magic::cfront::procdef procname path...</p><p>::fileutil::magic::cfront::install path...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides the frontend of a compiler of <a href="/docs/linux/man/5-magic/">magic</a>(5) files into recognizers based on the <b>fileutil::magic::rt</b> recognizer runtime package. For the generator backed used by this compiler see the package <b>fileutil::magic::cgen</b>.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::fileutil::magic::cfront::compile</b> <i>path</i>...</dt> 
<dd>This command takes the paths of one or more files and directories and compiles all the files, and the files in all the directories into a single analyzer for all the file types specified in these files. It returns a list whose first item is a list per-file dictionaries of analyzer scripts and whose second item is a list of analyzer commands. <p>All the files have to be in the format specified by <a href="/docs/linux/man/5-magic/">magic</a>(5).</p> <p>The result of the command is a Tcl script containing the generated recognizer.</p> </dd> 
<dt><b>::fileutil::magic::cfront::procdef</b> <i>procname</i> <i>path</i>...</dt> 
<dd>This command behaves like <b>::fileutil::magic::cfront::compile</b> with regard to the specified path arguments, then wraps the resulting recognizer script into a procedure named <i>procname</i>, puts code setting up the namespace of <i>procname</i> in front, and returns the resulting script.</dd> 
<dt><b>::fileutil::magic::cfront::install</b> <i>path</i>...</dt> 
<dd>This command uses <b>::fileutil::magic::cfront::procdef</b> to compile each of the paths into a recognizer procedure and installs the result in the current interpreter. <p>The name of each new procedure is derived from the name of the file/directory used in its creation, with file/directory &quot;<i>FOO</i>&quot; causing the creation of procedure <b>::fileutil::magic::/FOO::run</b>.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>fileutil :: magic</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-file/">file</a>(1), fileutil, <a href="/docs/linux/man/5-magic/">magic</a>(5)</p> <h2>KEYWORDS</h2>
<p>file recognition, file type, file utilities, mime, type</p> <h2>CATEGORY</h2>
<p>Programming tools</p>
