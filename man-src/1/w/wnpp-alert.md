---
title: "wnpp-alert(1)"
name: "wnpp-alert"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wnpp-alert/"
description: "wnpp-alert – check for installed packages up for adoption or orphaned"
---

<p>wnpp-alert – check for installed packages up for adoption or orphaned</p> <h2>SYNOPSIS</h2>
<pre><code>wnpp-alert [--diff] [package ...]
wnpp-alert --help|--version</code></pre><h2>DESCRIPTION</h2>
<p><b>wnpp-alert</b> downloads the lists of packages which have been orphaned (O), are up for adoption (RFA), or the maintainer has asked for help (RFH) from the WNPP webpages, and then outputs a list of packages installed on the system, or matching the listed packages, which are in those lists.</p>
<p>Note that WNPP, and therefore <b>wnpp-alert</b>'s output, is source package based.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--diff</b>, <b>-d</b></dt> 
<dd>If the <i>$XDG_CACHE_HOME/devscripts</i> directory exists, compare the output of <b>wnpp-alert</b> to the previous output (cached in the file <i>wnpp-diff</i>) and output the differences.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show a summary of options.</dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Show version and copyright information.</dd>
</dl> <h2>SEE ALSO</h2>
<p>https://www.debian.org/devel/wnpp</p> <h2>AUTHOR</h2>
<p><b>wnpp-alert</b> was written by Arthur Korn &lt;arthur@korn.ch&gt; and modified by Julian Gilbey &lt;jdg@debian.org&gt; for the devscripts package. It is in the public domain.</p>
