---

title: "fastjar(1)"
name: "fastjar"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastjar/"
description: "fastjar – archive tool for Java archives"
---

<p>fastjar – archive tool for Java archives</p> <h2>SYNOPSIS</h2>
<pre><code>fastjar -ctxu [OPTIONS] [jar-file] [manifest-file] [-C dir] files...</code></pre><h2>DESCRIPTION</h2>
<p>&quot;fastjar&quot; is an implementation of Sun's jar utility that comes with the JDK, written entirely in C, and runs in a fraction of the time while being feature compatible.</p>
<p>If any file is a directory then it is processed recursively. The manifest file name and the archive file name needs to be specified in the same order the <b>-m</b> and <b>-f</b> flags are specified.</p> <h2>OPTIONS</h2>
<p>Exactly one of the following actions must be specified:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Create new archive.</dd> 
<dt><b>-t</b></dt> 
<dd>List table of contents for archive.</dd> 
<dt><b>-x</b></dt> 
<dd>Extract named (or all) files from archive.</dd> 
<dt><b>-u</b></dt> 
<dd>Update existing archive.</dd>
</dl>
<p>The following parameters are optional:</p>
<dl> 
<dt><b>-@</b></dt> 
<dd>Read the names of the files to add to the archive from stdin. This option is supported only in combination with <b>-c</b> or <b>-u</b>. Non standard option added in the GCC version.</dd> 
<dt><b>-C</b> <i>directory</i></dt> 
<dd>Change to the <i>directory</i> and include the following file.</dd> 
<dt><b>-E</b></dt> 
<dd>Prevent fastjar from reading the content of a directory when specifying one (and instead relying on the provided list of files to populate the archive with regard to the directory entry). Non standard option added in the GCC version.</dd> 
<dt><b>-M</b></dt> 
<dd>Do not create a manifest file for the entries.</dd> 
<dt><b>-i</b></dt> 
<dd>Generate an index of the packages in this jar and its Class-Path.</dd> 
<dt><b>-J</b></dt> 
<dd>All options starting with <b>-J</b> are ignored.</dd> 
<dt><b>-0</b></dt> 
<dd>Store only; use no ZIP compression.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-f</b> <i>archive</i></dt> 
<dd>Specify archive file name.</dd> 
<dt><b>-m</b> <i>manifest</i></dt> 
<dd>Include manifest information from specified <i>manifest</i> file.</dd> 
<dt><b>-v</b></dt> 
<dd>Generate verbose output on standard output.</dd>
</dl>
<p>Parameters of the form @option{@}<i>FILE</i> are considered to be names of files, and are expanded with the contents of the file.</p>
<p>All remaining options are considered to be names of files.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-gcj/">gcj</a></i>(1), <i><a href="/docs/linux/man/1-gij/">gij</a></i>(1), <i><a href="/docs/linux/man/1-grepjar/">grepjar</a></i>(1) and the Info entry for <i>gcj</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002, 2007, 2008 Matthias Klose</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version. A copy of the license is included in the man page <i><a href="/docs/linux/man/7-gfdl/">gfdl</a></i>(7).</p>
