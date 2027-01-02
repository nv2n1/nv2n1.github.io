---
title: "miwm(1)"
name: "miwm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-miwm/"
description: "miwm – a minimal appearance, full-function window manager"
---

<p>miwm – a minimal appearance, full-function window manager</p> <h2>SYNOPSIS</h2>
<pre><code>miwm</code></pre><h2>DESCRIPTION</h2>
<p><i>MIWM</i> is Ben Wise's <i>MI</i>nimal <i>W</i>indow <i>M</i>anager. It is pronounced 'my whim'.</p>

<p>The goal of <i>miwm</i> is to be a fully functional window manager, while retaining a very spare (Zen or Spartan, as you please) appearance and command-set.</p> <h2>WARNING</h2>
<p>This man page is <b>VERY MUCH</b> under construction. It is not complete, and blatantly contains leftover pieces of the man page I used as a template. Do not rely on anything you find here.</p> <h2>COMMANDS</h2>
<p>The notation for describing commands is that <i>Mouse-1-frame</i> means 'button 1 click on frame', <i>C-Mouse-3-root</i> means 'control button 3 click on root',</p>
<dl> 
<dt><b>Mouse-1-frame</b></dt> 
<dd>Raise.</dd> 
<dt><b>Mouse-2-frame</b></dt> 
<dd>Move. <b>Mouse-2-root</b> Select virtual workspace.</dd> 
<dt><b>Mouse-3-frame</b></dt> 
<dd>Hide.</dd>
</dl>
<p>Filenames passed to <i>miwm</i> can be directories or deleted files. If a directory that is not deleted is passed to <i>miwm,</i> then the deleted files or directories in it will be restored; if the recursive option is specified, then all deleted files or directories in any of its children will be restored as well.</p>
<p>The shell wildcards <i>*</i> and <i>?</i>, as well as shell brace notation using <i>[</i> and <i>]</i>, are interpreted correctly by <i>miwm.</i> It is possible to pass wildcards to the program without the wildcards being intercepted by the shell by setting <i>noglob</i> (in <i>csh</i>) or by quoting the wildcards. To delete a file that actually has a wildcard in its name, you must precede the quoted wildcard with a quoted backslash.</p>
<p>If no files are specified on the command line, <i>miwm</i> goes into interactive mode. In interactive mode, the user is prompted to enter files to be restored, one file per line. Typing a carriage return on an empty prompt line exits the program.</p>
<p>Wildcards and quoting backslashes can be entered directly at the prompt without any shell interference (which is the main reason there is an interactive mode).</p> <h2>OPTIONS</h2>
<p><i>Miwm</i> No command-line options.</p> <h2>KNOWN BUGS</h2>
<p>The code is too complicated. No icon support.</p> <h2>SEE ALSO</h2>
<p>9wm(1), aewm(1)</p> <h2>AUTHOR</h2>
<p>Ben Paul Wise</p> <h2>RESTRICTIONS</h2>
<p>Copyright (c) 1998-2003 by Ben Paul Wise. All rights reserved. <i>MIWM</i>(1) specifies the terms and conditions for redistribution.</p>
