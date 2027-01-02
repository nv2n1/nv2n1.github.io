---
title: "rmgdiff(1)"
name: "rmgdiff"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rmgdiff/"
description: "rmgdiff – use almost any graphical file difference browser to recursively view the differences between two directories."
---

<p>rmgdiff – use almost any graphical file difference browser to recursively view the differences between two directories.</p> <h2>SYNOPSIS</h2>
<pre><code>rmgdiff [-b] [-d] [-g gui] [-n] dir1 dir2</code></pre><h2>DESCRIPTION</h2>
<p><i>rmgdiff</i> is an awk script that works in conjunction with almost any graphical file difference browser. It is known to work with <i>mgdiff</i>, <i>tkdiff</i>, and <i>xdiff</i>.</p>
<p>Unless I am mistaken, most of the GUI difference viewers (except for emacs) do not have built-in support for recursing down two directories, but <i>diff</i> does. Based on <i>diff</i>'s output, <i>rmgdiff</i> decides when to invoke the graphical difference viewer.</p>
<p>In addition, <i>rmgdiff</i> also collates <i>diff</i>'s output. As soon as a new difference is encountered in a text file, <i>rmgdiff</i> will print to standard output the name of the file that both directories have in common. It will then start the GUI and block until the user exits. As more text files with differences are found, the GUI will be started up again.</p>
<p>In the interim, <i>rmgdiff</i> will keep track of differences in binary (non-text) files. It organizes the binary files as executables, shared libraries, static libraries, object files, and other. Only after all the text files have been displayed will <i>rmgdiff</i> report the binary differences.</p>
<p>It also keeps track of files and directories that <i>diff</i> reports as being only in one directory or another. <i>rmgdiff</i> organizes these entries by directory. Thus, files in one directory will be reported in one block, and files that are in the other directory will be reported in a different block.</p>
<p>In addition to printing the name of the files that are different, <i>rmgdiff</i> defaults to printing the relevant portion of the output from the <i>file</i> command. This has the unfortunate side-effect of slowing things down; however, I find this information to be invaluable. If you're just looking for a fast way to collate <i>diff</i>'s output, try piping it into <i>sort</i> instead.</p>
 <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Sets the basic reporting mode. In basic mode, rmgdiff reports only file names. It does not report the file types involved.</dd> 
<dt><b>-c</b></dt> 
<dd>By default, files relating to <i>CVS</i> are ignored by <i>rmgdiff</i>. If you want to include CVS files, use this option.</dd> 
<dt><b>-d</b></dt> 
<dd>Sets <i>rmgdiff</i> to print way too much debugging information.</dd> 
<dt><b>-g</b> <i>gui</i></dt> 
<dd>Tells <i>rmgdiff</i> which gui you would like to use for viewing differences. By default, <i>mgdiff</i> is used. You can also set $RMGDIFF_GUI in your environment, but it can be overridden with this option.</dd> 
<dt><b>-n</b></dt> 
<dd><i>rmgdiff</i> will not invoke the gui. This is useful, if you only want to view the collated output.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Serice (paul@serice.net)</p>
