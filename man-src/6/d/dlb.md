---
title: "dlb(6)"
name: "dlb"
section: "6"
letter: "d"
url: "/docs/linux/man/6-dlb/"
description: "dlb – NetHack data librarian"
---

<p>dlb – NetHack data librarian</p> <h2>SYNOPSIS</h2>
<pre><code>dlb { xct } [ vfIC ] arguments... [ files... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Dlb</i> is a file archiving tool in the spirit (and tradition) of tar for NetHack version 3.1 and higher. It is used to maintain the archive files from which NetHack reads special level files and other read-only information. Note that like tar the command and option specifiers are specified as a continuous string and are followed by any arguments required in the same order as the option specifiers.</p>
<p>^?ALLDOCS This facility is optional and may be excluded during NetHack configuration. ^: ^?DLB This facility is optional but is included in this NetHack configuration. ^: This facility is optional and was excluded from this NetHack configuration. ^. ^.</p> <h2>COMMANDS</h2>
<p>The <b>x</b> command causes <i>dlb</i> to extract the contents of the archive into the current directory.</p>
<p>The <b>c</b> command causes <i>dlb</i> to create a new archive from files in the current directory.</p>
<p>The <b>t</b> command lists the files in the archive.</p> <h2>OPTIONS AND ARGUMENTS</h2>
<p>v	verbose output</p>
<p>f archive	specify the archive. Default if f not specified is LIBFILE (usually the nhdat file in the playground).</p>
<p>I lfile	specify the file containing the list of files to put in to or extract from the archive if no files are listed on the command line. Default for archive creation if no files are listed is LIBLISTFILE.</p>
<p>C dir	change directory. Changes directory before trying to read any files (including the archive and the lfile).</p> <h2>EXAMPLES</h2>
<p>Create the default archive from the default file list: <br/> dlb c</p>
<p>List the contents of the archive 'foo': <br/> dlb tf foo</p> <h2>AUTHOR</h2>
<p>Kenneth Lorber</p> <h2>SEE ALSO</h2>
<p>nethack(6), <a href="/docs/linux/man/1-tar/">tar</a>(1)</p> <h2>BUGS</h2>
<p>Not a good tar emulation; - does not mean stdin or stdout. Should include an optional compression facility. Not all read-only files for NetHack can be read out of an archive; examining the source is the only way to know which files can be.</p> <h2>COPYRIGHT</h2>
<p>This file is Copyright (C) Kenneth Lorber and was last modified 2018/04/25 (version NetHack-3.6.0:1.7). NetHack may be freely redistributed. See license for details.</p>
