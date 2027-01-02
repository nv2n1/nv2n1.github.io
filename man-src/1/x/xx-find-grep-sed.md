---
title: "xx-find-grep-sed(1)"
name: "xx-find-grep-sed"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xx-find-grep-sed/"
description: "xxdiff-scripts – Tools that allow automation of tasks with xxdiff"
---

<p>xxdiff-scripts – Tools that allow automation of tasks with xxdiff</p> <h2>SYNOPSIS</h2>
<pre><code>xx-cvs-diff, xx-svn-diff, xx-*</code></pre><h2>DESCRIPTION</h2>
<p><b>xxdiff(1)</b> is a graphical file and directories comparison and merge tool.</p>
<p>xxdiff-scripts is a collection of python scripts around xxdiff that allows automation of various diff, review and merge tasks using xxdiff.</p>
 <h2>COMMANDS</h2>
<p>All the programs in xxdiff-scripts script collection support the usual GNU command line syntax and have a --help option that has detailed information about the options supported.</p>

<dl> 
<dt><b>svn-foreign</b></dt> 
<dd>svn-foreign runs 'svn status' on the given Subversion checkout directories, to find out which files are unaccounted for and allows dealing with the files interactively.  </dd> 
<dt><b>termdiff</b></dt> 
<dd>This is a single file, curses-based version of xxdiff in Python (work-in-progress).  </dd> 
<dt><b>xx-cond-replace</b></dt> 
<dd>xx-cond-replace is a script to conditionally replace an original by a generated file.  </dd> 
<dt><b>xx-cvs-diff</b></dt> 
<dd>xx-cvs-diff invokes 'cvs diff' with the given file arguments, and allows a xxdiff preview of the current changes made in a cvs checkout.  </dd> 
<dt><b>xx-cvs-revcmp</b></dt> 
<dd>xx-cvs-revcmp displays file differences with the current or a previous CVS version.  </dd> 
<dt><b>xx-diff-proxy</b></dt> 
<dd>xx-diff-proxy is a wrapper script for xxdiff that presents options that are the same as the diff or diff3 commands. This can be used with programs that expect to call diff/diff3 to present differences to users, and can be configured with a different diff program.  </dd> 
<dt><b>xx-encrypted</b></dt> 
<dd>xx-encrypted is a script to compare and merge contents of encrypted files relatively safely.  </dd> 
<dt><b>xx-filter</b></dt> 
<dd>xx-filter walks a directory hierarchy, selects some files to be processed, performs replacements in files and confirms the application of changes via xxdiff.  </dd> 
<dt><b>xx-find-grep-sed</b></dt> 
<dd>xx-find-grep-sed walks a directory hierarchy, selects some files to be processed and performs global sed-like replacements in the set of files.  </dd> 
<dt><b>xx-hg-merge</b></dt> 
<dd>xx-hg-merge implements an interface compatible with hgmerge. Basically, it needs to exit with 0 on success, and to place the results of the merge in the 'left' file.  </dd> 
<dt><b>xx-match</b></dt> 
<dd>xx-match is a script for invoking xxdiff on matching files using the basename of the files.  </dd> 
<dt><b>xx-p4-unmerge</b></dt> 
<dd>A wrapper script that will split up a p4 file with merge conflicts to three files and invoke xxdiff on it.  </dd> 
<dt><b>xx-pyline</b></dt> 
<dd>xx-pyline walks a directory hierarchy, selects some files to be processed and runs a given Python code on each line of the input. xxdiff is presented to confirm application of the changes.  </dd> 
<dt><b>xx-rename</b></dt> 
<dd>xx-rename walks a directory hierarchy, selects some files to be processed and perform a replacement of a one string to another in the files and confirm the application of changes via xxdiff.  </dd> 
<dt><b>xx-sql-schemas</b></dt> 
<dd>xx-sql-schemas dumps the schemas for two PostgreSQL databases, re-orders the contents so that they diff nicely, and spawns xxdiff on the results.  </dd> 
<dt><b>xx-svn-diff</b></dt> 
<dd>xx-svn-diff invokes xxdiff for all modified files in the given Subversion checkout area.  </dd> 
<dt><b>xx-svn-resolve</b></dt> 
<dd>xx-svn-resolve invokes xxdiff with a 3-way merge view for all files in a Subversion checkout whose conflicts need to be resolved. Depending on the exit status, xxdiff also calls 'svn resolve' on the files.  </dd> 
<dt><b>xx-svn-review</b></dt> 
<dd>xx-svn-review exports two SVN revision and reviews them.  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i>/usr/share/doc/xxdiff-scripts/html/xxdiff-scripts.html</i></dt> 
<dd>A description of the Python scripts and infrastructure that is provided around xxdiff, to facilitate implementing processes requiring display and selection of differences.</dd> 
<dt><i>/usr/share/doc/xxdiff-scripts/txt/xxdiff-scripts.txt.gz</i></dt> 
<dd>The above documentation in plain text.</dd> 
<dt>xxdiff(1)</dt> 
<dd>The xxdiff manual page</dd>
</dl> <h2>AUTHOR</h2>
<p>xxdiff was written by Martin Blais &lt;blais@furius.ca&gt;</p>
<p>This manual page was written by Y Giridhar Appaji Nag &lt;giridhar@appaji.net&gt; for the Debian project (but may be used by others).</p>
