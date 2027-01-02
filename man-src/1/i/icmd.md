---
title: "icmd(1)"
name: "icmd"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icmd/"
description: "imv, icp – Rename or copy a file by editing the destination name using GNU readline."
---

<p>imv, icp – Rename or copy a file by editing the destination name using GNU readline.</p> <h2>SYNOPSIS</h2>
<p>imv [OPTION] FILE...</p><p>icp [OPTION] FILE...</p><h2>DESCRIPTION</h2>
<p>This manual page document describes the <b>icmd</b>, <b>imv</b>, and <b>icp</b> commands.</p>
<p><b>imv</b> is a program to interactively rename a single file. It does this by allowing the file name to be edited inline with GNU readline. This is very similar to using <b><a href="/docs/linux/man/1-mv/">mv</a></b>(1) and editing the filename on the shell command-line, with one exception - the filename does not have to be typed twice.</p>
<p>The <b>imv</b> program normally executes <b><a href="/docs/linux/man/1-mv/">mv</a></b>(1) to do the actual renaming. This can however be changed with the --command option.</p>
<p><b>icp</b> is identical to <b>imv</b> except that a file is copied with <b><a href="/docs/linux/man/1-cp/">cp</a></b>(1) instead. Both these commands are symbolic links to the <b>icmd</b> command.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
<p>All options except those listed below are passed to either <b>mv</b>, <b>cp</b> or the command specified by --command.</p>
<dl> 
<dt><b>--command</b>=<i>FILE</i></dt> 
<dd>Specify command to run instead of the default `mv' or `cp'. You do not need to specify the directory name of FILE if FILE is found in the current path (as set by the $PATH environment variable). <p>It is assumed that the command specified accepts the same set of long and short options that require an argument as mv or cp. If not, you should specify those options with --arg-options (see below). Also note that --arg-options is not needed as long as you specify option and option value in a single word, like `--suffix=bak' instead of `--suffix bak' when passing extra options to mv via imv.</p>  </dd> 
<dt><b>--arg-options</b>=<i>OPTION</i>[,<i>OPTION</i>...]</dt> 
<dd>Specify what comma-separated options for mv, cp, or the command specified with --command require an argument. Options may be short (e.g. -S) as well as long (e.g. --suffix). The default list for mv is `t,S,reply,suffix,target-directory', and the list for cp is `t,S,Z,no-preserve,sparse,suffix,context,target-directory'. (These lists are complete and correct for GNU Coreutils 5.97.) <p>This list is necessary because icmd needs to know what arguments specified on the command line are files to move/copy, or option values (following an option).</p> </dd> 
<dt><b>--pass-through</b></dt> 
<dd>Run mv/cp (or the command specified with --command) if two or more arguments are specified. This way imv/icp can be used as an alias for mv/cp (see below).</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Using imv as a Bash alias for mv: <br/> <b>alias mv=imv --pass-through -i</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<i>oskar@osk.mine.nu</i>&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mv/">mv</a></b>(1), <b><a href="/docs/linux/man/1-cp/">cp</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The author of <b>renameutils</b> and this manual page is Oskar Liljeblad &lt;<i>oskar@osk.mine.nu</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001, 2002, 2004, 2005, 2007, 2008 Oskar Liljeblad</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
