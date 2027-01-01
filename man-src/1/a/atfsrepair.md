---
title: "atfsrepair(1)"
name: "atfsrepair"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atfsrepair/"
description: "atfsrepair – repair corrupted AtFS repository, or convert old repository to new format."
---

<p>atfsrepair – repair corrupted AtFS repository, or convert old repository to new format.</p> <h2>SYNOPSIS</h2>
<pre><code>atfsrepair [-Ceinqv] file1 ...</code></pre><h2>DESCRIPTION</h2>
<p><i>Atfsrepair</i> checks the AtFS repository for inconsistencies in the a given file history. If a corrupted archive file is found in the repository, atfsrepair tries to repair it by reconstructing missing parts and eliminating inconsistencies. Without a <i>file</i> argument, atfsrepair handles the complete repository. Atfsrepair is interactive and (hopefully) self explanatory.</p>
<p>If you have permission problems, e.g. your AtFS repository grants group write permission but another user from your group can still not save data to the repository, atfsrepair is also the right thing to do. The programs straightens permission bits within the repository.</p>
<p>Atfsrepair automatically updates archive files, when the archive file format or the arrangement of archive files within the AtFS subdirectory was changed. Before taking any permanent action, atfsrepair asks the user for a confirmation. This behaviour can be switched off by either the -n or the -q option (see below).</p>
<p>Atfsrepair shall not be called concurrently with other applications on an AtFS repository. Make sure, that nobody else works on the repository to be repaired as atfsrepair may ignore existing archive locks and does not set own locks.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><i>-C</i></b></dt> 
<dd>This option causes atfsrepair to try it's hand at a derived object cache.</dd> 
<dt><b><i>-e</i></b></dt> 
<dd>Edit Mode. Invoking atfsrepair with this option rather serves for manipulating archive files than for repairing them. It shall only be used by <i>very experienced</i> users. For nearly every item in the archive file, <i>atfsrepair</i> asks the caller for confirmation or modification. Beware, this level of verbosity can be very annoying when the archive file is big.</dd> 
<dt><b><i>-i</i></b></dt> 
<dd>Interactive mode (default).</dd> 
<dt><b><i>-n</i></b></dt> 
<dd>Non-interactive mode. In this mode, atfsrepair tries to repair corrupted archive files without human assistance. It does not perform any user interaction and behaves as if the user would always choose the default decision in interactive mode.</dd> 
<dt><b><i>-q</i></b></dt> 
<dd>Quiet mode. Same as <i>-n</i> but also supresses all informative messages. Only error messages will be displayed.</dd> 
<dt><b><i>-v</i></b></dt> 
<dd>Print current version number. No file processing is done.</dd>
</dl> <h2>SEE ALSO</h2>
<p>afarchive(5)</p> <h2>BUGS</h2>
<p>Dates appear in internal form (seconds since 1970) rather than in human readable form.</p> <h2>AUTHOR</h2>
<p>Andreas.Lampen@cs.tu-berlin.de</p>
