---
title: "msiextract(1)"
name: "msiextract"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msiextract/"
description: "msiextract – extract the files contained in Windows Installer packages"
---

<p>msiextract – extract the files contained in Windows Installer packages</p> <h2>SYNOPSIS</h2>
<pre><code>msiextract [&lt;option&gt; [&lt;option&gt; ...]] &lt;MSI file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>msiextract</b> extracts the files contained in Windows Installer packages (.MSI files).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b>, <b>--directory</b> &lt;<i>directory</i>&gt;</dt> 
<dd>Extract to the given <i>directory</i>.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List the files only.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl>
<p>More than one of <b>-t</b>, <b>-s</b> or <b>-S</b> may be specified.</p> <h2>AUTHORS</h2>
<p><b>msiextract</b> was written by Marc-André Lureau for Red Hat, Inc. This manual page was adapted from the program usage information by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>msiextract</b> version 0.93.</p>
