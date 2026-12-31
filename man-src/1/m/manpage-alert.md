---

title: "manpage-alert(1)"
name: "manpage-alert"
section: "1"
letter: "m"
url: "/docs/linux/man/1-manpage-alert/"
description: "manpage-alert – check for binaries without corresponding manpages"
---

<p>manpage-alert – check for binaries without corresponding manpages</p> <h2>SYNOPSIS</h2>
<pre><code>manpage-alert [options] [paths]</code></pre><h2>DESCRIPTION</h2>
<p><b>manpage-alert</b> searches the given list of paths for binaries without corresponding manpages.</p>
<p>If no <i>paths</i> are specified on the command line, the path list <i>/bin /sbin /usr/bin /usr/sbin /usr/games</i> will be assumed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h,</b><b>--help</b></dt> 
<dd>Show a summary of options.</dd> 
<dt><b>-V,</b><b>--version</b></dt> 
<dd>Show version and copyright information.</dd> 
<dt><b>-f,</b><b>--file</b></dt> 
<dd>Show filenames of missing manpages without any leading text.</dd> 
<dt><b>-p,</b><b>--package</b></dt> 
<dd>Show filenames of missing manpages with their package name.</dd> 
<dt><b>-n,</b><b>--no-stat</b></dt> 
<dd>Do not show statistics at the end.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>manpage-alert</b> was written by Branden Robinson and modified by Julian Gilbey &lt;jdg@debian.org&gt; and Adam D. Barratt &lt;debian-bts@adam-barratt.org.uk&gt; (who also wrote this manpage) for the devscripts package.</p>
<p>This manpage and the associated program are licensed under the terms of the GPL, version 2 or later.</p>
