---
title: "svn-clean(1)"
name: "svn-clean"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svn-clean/"
description: "svn-clean – Wipes out unversioned files from Subversion working copy"
---

<p>svn-clean – Wipes out unversioned files from Subversion working copy</p> <h2>SYNOPSIS</h2>
<pre><code>svn-clean [options] [directory or file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>svn-clean</b> will scan the given files and directories recursively and find unversioned files and directories (files and directories that are not present in the Subversion repository). After the scan is done, these files and directories will be deleted.</p>
<p>If no file or directory is given, <b>svn-clean</b> defaults to the current directory (&quot;.&quot;).</p>
<p><b>svn-clean</b> uses the SVN Perl modules if they are available. This is much faster than parsing the output of the <b>svn</b> command-line client.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--exclude</b></dt> 
<dd>A regular expression for filenames to be excluded. For example, the following command will skip files ending in &quot;.zip&quot;:</dd>
</dl> 
<p>svn-clean --exclude '\.zip$'</p> <p>Multiple exclude patterns can be specified. If at least one matches, then the file is skipped. For example, the following command will skip files ending in &quot;.jpg&quot; or &quot;.png&quot;:</p>

<p>svn-clean --exclude '\.jpg$' --exclude '\.png$'</p> <p>The following command will skip the entire &quot;build&quot; subdirectory:</p>

<p>svn-clean --exclude '^build(/|$)'</p> 
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Files to which you do not have delete access (if running under VMS) or write access (if running under another OS) will not be deleted unless you use this option.</dd> 
<dt><b>-N</b>, <b>--non-recursive</b></dt> 
<dd>Do not search recursively for unversioned files and directories. Unversioned directories will still be deleted along with all their contents.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not print progress info. In particular, do not print a message each time a file is examined, giving the name of the file, and indicating whether &quot;rmdir&quot; or &quot;unlink&quot; is used to remove it, or that it's skipped.</dd> 
<dt><b>-p</b>, <b>--print</b></dt> 
<dd>Do not delete anything. Instead, print the name of every file and directory that would have been deleted.</dd> 
<dt><b>-?</b>, <b>-h</b>, <b>--help</b></dt> 
<dd>Prints a brief help message and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd>
</dl> <h2>AUTHOR</h2>
<p>Simon Perreault &lt;nomis80@nomis80.org&gt;</p>
