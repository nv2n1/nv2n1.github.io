---
title: "pyrcc5(1)"
name: "pyrcc5"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyrcc5/"
description: "pyrcc5 – compile Qt resource files for PyQt5 applications"
---

<p>pyrcc5 – compile Qt resource files for PyQt5 applications</p> <h2>SYNOPSIS</h2>
<pre><code>pyrcc5 [OPTION]... FILES</code></pre><h2>DESCRIPTION</h2>
<p><b>pyrcc5</b> takes a Qt Resource File (.qrc) and converts it into a Python module which can be imported into a PyQt5 application. All files loaded by Qt that are prefixed with a colon will be loaded from the resources rather than the file system.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Show a summary of the options.</dd> 
<dt><b>-version</b></dt> 
<dd>Display the version number and exit.</dd> 
<dt><b>-o</b> <i>FILE</i></dt> 
<dd>Write the generated output to <i>FILE</i> instead of stdout.</dd> 
<dt><b>-threshold</b> <i>LEVEL</i></dt> 
<dd>Set the threshold above which files should be compressed.</dd> 
<dt><b>-compress</b> <i>LEVEL</i></dt> 
<dd>Set the compression level for all input files.</dd> 
<dt><b>-root</b> <i>PATH</i></dt> 
<dd>Search all resource referenced in a .qrc file under <i>PATH</i>.</dd> 
<dt><b>-no-compress</b></dt> 
<dd>Do not compress the resource files at all.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written for Debian GNU/Linux by Torsten Marek &lt;shlomme@debian.org&gt;, but may freely be used by others.</p>
