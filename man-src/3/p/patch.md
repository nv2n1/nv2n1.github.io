---
title: "patch(3)"
name: "patch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-patch/"
description: "textutil::patch – Application of uni-diff patches to directory trees"
---

<p>textutil::patch – Application of uni-diff patches to directory trees</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require textutil::patch ?0.2?</p><p>::textutil::patch::apply basedirectory striplevel patch reportcmd</p><p>{*}reportcmd apply filename</p><p>{*}reportcmd fail filename hunk expected seen</p><p>{*}reportcmd fail-already filename hunk</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a single command which applies a patch in <i>unified format</i> [https://www.gnu.org/software/diffutils/manual/html_node/Detailed-Unified.html] to a directory tree.</p>
<dl> 
<dt><b>::textutil::patch::apply</b> <i>basedirectory</i> <i>striplevel</i> <i>patch</i> <i>reportcmd</i></dt> 
<dd>Applies the <i>patch</i> (text of the path, not file) to the files in the <i>basedirectory</i> using the specified <i>striplevel</i>. The result of the command is the empty string. <p>The <i>striplevel</i> argument is equivalent to option <b>-p</b> of the <b>patch</b> command.</p> <p>Errors are thrown when the <i>patch</i> does not parse, and nothing is done to the files in <i>basedirectory</i>.</p> <p>All activities during the application of the patch, including the inability to apply a hunk are reported through the command prefix <i>reportcmd</i> instead. Files with problems are left unchanged. Note however that this does <i>not prevent</i> changes to files with no problems, before and after the problematic file(s).</p> <p>The command prefix is called in 3 possible forms:</p> </dd>
</dl> <dl> 
<dt><b>{*}reportcmd</b> <b>apply</b> <i>filename</i></dt> 
<dd>The caller begins operation on file <i>fname</i>, applying all hunks collected for said file.</dd> 
<dt><b>{*}reportcmd</b> <b>fail</b> <i>filename</i> <i>hunk</i> <i>expected</i> <i>seen</i></dt> 
<dd>Application of hunk number <i>hunk</i> of file <i>filename</i> has failed. The command expected to find the text <i>expected</i>, and saw <i>seen</i> instead.</dd> 
<dt><b>{*}reportcmd</b> <b>fail-already</b> <i>filename</i> <i>hunk</i></dt> 
<dd>Application of hunk number <i>hunk</i> of file <i>filename</i> has failed. The command believes that this hunk has already been applied to the file.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>textutil</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>diff -ruN, diff, unified format, fossil, git, patch, unified format diff</p> <h2>CATEGORY</h2>
<p>Text processing</p>
